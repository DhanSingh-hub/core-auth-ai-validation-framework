# Test cases - BR31 BUYPASS ATL105 COMDATA Fleet Fleet

Build `full-atl105-9ce2e598bf`; mapping status **candidate**; merchants: **placeholder**; catalog `config/transaction_patterns.json` generated-2026-11-13.3.

Transaction-level test cases: each is a business transaction or flow run end to end. The spec's data-element rules are checked inside every step (rule checks); device rules are checkpoints. The test data is the request of each step; the expected response is on the test case, per step.

Naming: BR = `{Platform} {Spec} {Network} {Program}`; scenario = `{BR} {Transaction Category} – {Entry Mode}`; test case = `{BR} {Merchant} {Transaction Category} – {Entry Mode} {flow} → {outcome}`.

## Summary

| Measure | Value |
|---|---|
| Scenarios | 108 |
| Test cases | 243 |
| By status | blocked_no_test_data: 240, pending_sme: 3 |
| By polarity | Positive: 218, Negative: 25 |
| Verification | REJECTED_FINAL: 240, PASS: 3 |
| Verification level | REJECTED_FINAL: 240, PASS_WITH_ADVISORIES: 3 (PASS_WITH_ADVISORIES = no rule violated, but some constraints are not verifiable by the producer) |
| Response code tiers | FLAG: 204, ASSERT: 31, INFER: 8 |
| Scenarios with test cases | 18 / 108 |
| Validation | 381 finding(s) |

## By type

| Type | Test cases |
|---|---|
| happy_path Happy path | 71 |
| alternate_path Alternate path | 14 |
| decision_table Decision table | 16 |
| valid_flow Valid flow | 52 |
| fault_recovery Fault / recovery | 8 |
| idempotency_retry Idempotency / duplicate / retry | 4 |
| running_total Running total / state | 32 |
| pairwise Interaction (pairwise) | 4 |
| response_check Response / oracle check | 35 |
| invalid_transition Invalid state transition | 4 |
| single_rule_broken Single rule broken | 3 |

## BR31 BUYPASS ATL105 COMDATA Fleet Fleet


### BR31_TS1 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR31_TS1_TC1 | TC-010706 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | blocked_no_test_data |
| BR31_TS1_TC2 | TC-010707 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 083] | happy_path | 0 | 1: 0 (FLAG) | blocked_no_test_data |
| BR31_TS1_TC3 | TC-010708 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved | happy_path | 0 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR31_TS1_TC4 | TC-010709 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR31_TS1_TC5 | TC-010710 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR31_TS1_TC6 | TC-010711 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR31_TS1_TC7 | TC-010712 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR31_TS1_TC8 | TC-010713 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Terminal Capability Codes → approved | happy_path | 0 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR31_TS1_TC9 | TC-010714 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR31_TS1_TC10 | TC-010715 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR31_TS1_TC11 | TC-010716 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture via the alternate path for Clerk ID → approved | alternate_path | 0 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR31_TS1_TC12 | TC-010717 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture via the alternate path for Sub Table ID "18" → approved | alternate_path | 0 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR31_TS1_TC13 | TC-010718 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved | alternate_path | 0 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR31_TS1_TC14 | TC-010719 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture via the alternate path for POS Requirements → approved | alternate_path | 0 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR31_TS1_TC15 | TC-010720 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_no_test_data |
| BR31_TS1_TC16 | TC-010721 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | blocked_no_test_data |
| BR31_TS1_TC17 | TC-010722 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR31_TS1_TC18 | TC-010723 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR31_TS1_TC19 | TC-010724 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved | decision_table | 0 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR31_TS1_TC20 | TC-010725 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm) | decision_table | 0 | 1: 1 (FLAG) | blocked_no_test_data |
| BR31_TS1_TC21 | TC-010726 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | blocked_no_test_data |
| BR31_TS1_TC22 | TC-010727 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | blocked_no_test_data |
| BR31_TS1_TC23 | TC-010728 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (FLAG) | blocked_no_test_data |
| BR31_TS1_TC24 | TC-010729 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | blocked_no_test_data |
| BR31_TS1_TC25 | TC-010730 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | blocked_no_test_data |
| BR31_TS1_TC26 | TC-010731 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | blocked_no_test_data |
| BR31_TS1_TC27 | TC-010732 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | blocked_no_test_data |
| BR31_TS1_TC28 | TC-010733 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | blocked_no_test_data |
| BR31_TS1_TC29 | TC-010734 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | blocked_no_test_data |
| BR31_TS1_TC30 | TC-010735 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | blocked_no_test_data |
| BR31_TS1_TC31 | TC-010736 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | blocked_no_test_data |
| BR31_TS1_TC32 | TC-010737 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture on a POS terminal with online pin → approved (to confirm) | pairwise | 0 | 1: 0 (FLAG) | blocked_no_test_data |
| BR31_TS1_TC33 | TC-010738 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (Additional Information Data Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR31_TS1_TC34 | TC-010740 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR31_TS1_TC35 | TC-010741 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 0 | 1: 4 (ASSERT) | blocked_no_test_data |
| BR31_TS1_TC36 | TC-010742 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR31_TS1_TC37 | TC-010743 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME | happy_path | 6 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS1_TC38 | TC-010744 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME | happy_path | B | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS1_TC39 | TC-010745 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME | happy_path | E | 1: not stated by the spec (FLAG) | blocked_no_test_data |

### BR31_TS2 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR31_TS2_TC1 | TC-010746 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS2_TC2 | TC-010747 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS2_TC3 | TC-010748 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS2_TC4 | TC-010749 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS2_TC5 | TC-010750 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS2_TC6 | TC-010751 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS2_TC7 | TC-010752 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS2_TC8 | TC-010753 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Point-of-Service Terminal Capability Codes → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS2_TC9 | TC-010754 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS2_TC10 | TC-010755 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS2_TC11 | TC-010756 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture via the alternate path for Clerk ID → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS2_TC12 | TC-010757 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture via the alternate path for Sub Table ID "18" → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS2_TC13 | TC-010758 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS2_TC14 | TC-010759 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS2_TC15 | TC-010760 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS2_TC16 | TC-010761 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS2_TC17 | TC-010762 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS2_TC18 | TC-010763 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS2_TC19 | TC-010764 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS2_TC20 | TC-010765 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS2_TC21 | TC-010766 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS2_TC22 | TC-010767 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS2_TC23 | TC-010768 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS2_TC24 | TC-010769 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS2_TC25 | TC-010770 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS2_TC26 | TC-010771 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS2_TC27 | TC-010772 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS2_TC28 | TC-010773 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture on a POS terminal with online pin → approved (to confirm) (support to confirm) | pairwise | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS2_TC29 | TC-010774 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (Additional Information Data Segment returned) → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS2_TC30 | TC-010775 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS2_TC31 | TC-010776 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS2_TC32 | TC-010777 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS2_TC33 | TC-010778 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |

### BR31_TS3 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR31_TS3_TC1 | TC-010779 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC2 | TC-010780 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC3 | TC-010781 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Point-of-Service Entry Mode Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC4 | TC-010782 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC5 | TC-010783 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC6 | TC-010784 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC7 | TC-010785 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC8 | TC-010786 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Point-of-Service Terminal Capability Codes → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC9 | TC-010787 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC10 | TC-010788 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC11 | TC-010789 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture via the alternate path for Clerk ID → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC12 | TC-010790 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture via the alternate path for Sub Table ID "18" → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC13 | TC-010791 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC14 | TC-010792 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture via the alternate path for POS Requirements → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC15 | TC-010793 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC16 | TC-010794 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC17 | TC-010795 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC18 | TC-010796 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC19 | TC-010797 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC20 | TC-010798 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC21 | TC-010799 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC22 | TC-010800 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC23 | TC-010801 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC24 | TC-010802 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC25 | TC-010803 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC26 | TC-010804 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC27 | TC-010805 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC28 | TC-010806 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC29 | TC-010807 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC30 | TC-010808 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture on a POS terminal with online pin → approved (to confirm) (support to confirm) | pairwise | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC31 | TC-010809 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (Additional Information Data Segment returned) → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC32 | TC-010810 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC33 | TC-010811 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC34 | TC-010812 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS3_TC35 | TC-010813 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |

### BR31_TS4 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR31_TS4_TC1 | TC-010814 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS4_TC2 | TC-010815 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS4_TC3 | TC-010816 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Point-of-Service Entry Mode Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS4_TC4 | TC-010817 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS4_TC5 | TC-010818 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS4_TC6 | TC-010819 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS4_TC7 | TC-010820 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS4_TC8 | TC-010821 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Point-of-Service Terminal Capability Codes → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS4_TC9 | TC-010822 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS4_TC10 | TC-010823 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS4_TC11 | TC-010824 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture via the alternate path for Clerk ID → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS4_TC12 | TC-010825 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture via the alternate path for Sub Table ID "18" → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS4_TC13 | TC-010826 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS4_TC14 | TC-010827 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS4_TC15 | TC-010828 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS4_TC16 | TC-010829 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS4_TC17 | TC-010830 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS4_TC18 | TC-010831 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS4_TC19 | TC-010832 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS4_TC20 | TC-010833 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS4_TC21 | TC-010834 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS4_TC22 | TC-010835 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS4_TC23 | TC-010836 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS4_TC24 | TC-010837 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS4_TC25 | TC-010838 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS4_TC26 | TC-010839 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS4_TC27 | TC-010840 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS4_TC28 | TC-010841 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture on a POS terminal with online pin → approved (to confirm) (support to confirm) | pairwise | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS4_TC29 | TC-010842 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (Additional Information Data Segment returned) → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS4_TC30 | TC-010843 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS4_TC31 | TC-010844 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS4_TC32 | TC-010845 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS4_TC33 | TC-010846 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |

### BR31_TS5 BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR31_TS5_TC1 | TC-010847 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | blocked_no_test_data |
| BR31_TS5_TC2 | TC-010848 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 083] | happy_path | 3 | 1: 2 (FLAG) | blocked_no_test_data |
| BR31_TS5_TC3 | TC-010849 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | blocked_no_test_data |
| BR31_TS5_TC4 | TC-010850 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | blocked_no_test_data |
| BR31_TS5_TC5 | TC-010851 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | blocked_no_test_data |
| BR31_TS5_TC6 | TC-010852 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | blocked_no_test_data |
| BR31_TS5_TC7 | TC-010853 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | blocked_no_test_data |
| BR31_TS5_TC8 | TC-010854 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | blocked_no_test_data |
| BR31_TS5_TC9 | TC-010855 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | blocked_no_test_data |
| BR31_TS5_TC10 | TC-010856 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | blocked_no_test_data |
| BR31_TS5_TC11 | TC-010857 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | blocked_no_test_data |
| BR31_TS5_TC12 | TC-010858 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | blocked_no_test_data |
| BR31_TS5_TC13 | TC-010859 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | blocked_no_test_data |
| BR31_TS5_TC14 | TC-010860 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only (Host Prompts Information returned) → approved | response_check | 3 | 1: 2 (ASSERT) | blocked_no_test_data |
| BR31_TS5_TC15 | TC-010861 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | blocked_no_test_data |

### BR31_TS6 BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR31_TS6_TC1 | TC-010863 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS6_TC2 | TC-010864 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 083] (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS6_TC3 | TC-010865 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS6_TC4 | TC-010866 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS6_TC5 | TC-010867 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS6_TC6 | TC-010868 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS6_TC7 | TC-010869 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS6_TC8 | TC-010870 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS6_TC9 | TC-010871 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS6_TC10 | TC-010872 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 3 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS6_TC11 | TC-010873 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> S -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS6_TC12 | TC-010874 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS6_TC13 | TC-010875 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS6_TC14 | TC-010876 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS6_TC15 | TC-010877 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | blocked_no_test_data |

### BR31_TS7 BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR31_TS7_TC1 | TC-010878 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS7_TC2 | TC-010879 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) [Card Type 083] (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS7_TC3 | TC-010880 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS7_TC4 | TC-010881 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS7_TC5 | TC-010882 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS7_TC6 | TC-010883 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS7_TC7 | TC-010884 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS7_TC8 | TC-010885 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS7_TC9 | TC-010886 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS7_TC10 | TC-010887 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 3 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS7_TC11 | TC-010888 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> S -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS7_TC12 | TC-010889 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS7_TC13 | TC-010890 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS7_TC14 | TC-010891 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (Host Prompts Information returned) → approved (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS7_TC15 | TC-010892 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS7_TC16 | TC-010893 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | blocked_no_test_data |

### BR31_TS8 BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR31_TS8_TC1 | TC-010894 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS8_TC2 | TC-010895 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 083] (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS8_TC3 | TC-010896 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS8_TC4 | TC-010897 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS8_TC5 | TC-010898 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS8_TC6 | TC-010899 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS8_TC7 | TC-010900 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS8_TC8 | TC-010901 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS8_TC9 | TC-010902 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS8_TC10 | TC-010903 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 3 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS8_TC11 | TC-010904 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> S -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS8_TC12 | TC-010905 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS8_TC13 | TC-010906 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS8_TC14 | TC-010907 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS8_TC15 | TC-010908 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | blocked_no_test_data |

### BR31_TS9 BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR31_TS9_TC1 | TC-010909 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | blocked_no_test_data |
| BR31_TS9_TC2 | TC-010910 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 083] | happy_path | 7 | 1: 0 (FLAG) | blocked_no_test_data |
| BR31_TS9_TC3 | TC-010911 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved | valid_flow | 7 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | blocked_no_test_data |
| BR31_TS9_TC4 | TC-010912 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved | valid_flow | 7 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | blocked_no_test_data |
| BR31_TS9_TC5 | TC-010913 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | blocked_no_test_data |

### BR31_TS10 BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR31_TS10_TC1 | TC-010915 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS10_TC2 | TC-010916 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS10_TC3 | TC-010917 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS10_TC4 | TC-010918 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS10_TC5 | TC-010919 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS10_TC6 | TC-010920 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | blocked_no_test_data |

### BR31_TS11 BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR31_TS11_TC1 | TC-010921 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS11_TC2 | TC-010922 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS11_TC3 | TC-010923 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS11_TC4 | TC-010924 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS11_TC5 | TC-010925 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS11_TC6 | TC-010926 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | blocked_no_test_data |

### BR31_TS12 BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR31_TS12_TC1 | TC-010927 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS12_TC2 | TC-010928 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS12_TC3 | TC-010929 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS12_TC4 | TC-010930 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS12_TC5 | TC-010931 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS12_TC6 | TC-010932 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | blocked_no_test_data |

### BR31_TS13 BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR31_TS13_TC1 | TC-010933 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Account Verification → approved (support to confirm) | happy_path | A | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS13_TC2 | TC-010934 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Account Verification → approved [Card Type 083] (support to confirm) | happy_path | A | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS13_TC3 | TC-010935 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | A -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS13_TC4 | TC-010936 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Account Verification (card issuer declines) → declined (support to confirm) | response_check | A | 1: not stated by the spec (FLAG) | blocked_no_test_data |

### BR31_TS14 BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR31_TS14_TC1 | TC-010937 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Account Verification → approved (support to confirm) | happy_path | A | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS14_TC2 | TC-010938 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Account Verification → approved [Card Type 083] (support to confirm) | happy_path | A | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS14_TC3 | TC-010939 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | A -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS14_TC4 | TC-010940 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Account Verification (card issuer declines) → declined (support to confirm) | response_check | A | 1: not stated by the spec (FLAG) | blocked_no_test_data |

### BR31_TS15 BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR31_TS15_TC1 | TC-010950 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Account Verification Account Number one byte over its documented maximum length (24) → declined (support to confirm) | single_rule_broken | Financial Transaction Request | not stated by the spec (FLAG) | pending_sme |
| BR31_TS15_TC2 | TC-010941 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Account Verification → approved (support to confirm) | happy_path | A | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS15_TC3 | TC-010942 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Account Verification → approved [Card Type 083] (support to confirm) | happy_path | A | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS15_TC4 | TC-010943 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | A -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS15_TC5 | TC-010944 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Account Verification (card issuer declines) → declined (support to confirm) | response_check | A | 1: not stated by the spec (FLAG) | blocked_no_test_data |

### BR31_TS16 BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR31_TS16_TC1 | TC-010945 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Account Verification → approved (support to confirm) | happy_path | A | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS16_TC2 | TC-010946 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Account Verification → approved [Card Type 083] (support to confirm) | happy_path | A | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS16_TC3 | TC-010947 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | A -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_no_test_data |
| BR31_TS16_TC4 | TC-010948 | BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Account Verification (card issuer declines) → declined (support to confirm) | response_check | A | 1: not stated by the spec (FLAG) | blocked_no_test_data |

### BR31_TS70 BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR31_TS70_TC1 | TC-010952 | BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Authorization Only Required field Product Code sent empty → declined (support to confirm) | single_rule_broken | Financial Transaction Request | not stated by the spec (FLAG) | pending_sme |

### BR31_TS76 BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR31_TS76_TC1 | TC-010951 | BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Contactless Mobile Commerce Device Merchandise Return User ID one byte over its documented maximum length (12) → declined (support to confirm) | single_rule_broken | Financial Transaction Request | not stated by the spec (FLAG) | pending_sme |

## Scenarios without test cases

- BR31_TS17 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe
- BR31_TS18 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR31_TS19 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed
- BR31_TS20 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR31_TS21 BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe
- BR31_TS22 BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe
- BR31_TS23 BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed
- BR31_TS24 BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device
- BR31_TS25 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe
- BR31_TS26 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR31_TS27 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed
- BR31_TS28 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR31_TS29 BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Magnetic Stripe
- BR31_TS30 BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe
- BR31_TS31 BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed
- BR31_TS32 BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device
- BR31_TS33 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe
- BR31_TS34 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR31_TS35 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed
- BR31_TS36 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR31_TS37 BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe
- BR31_TS38 BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe
- BR31_TS39 BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed
- BR31_TS40 BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device
- BR31_TS41 BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Magnetic Stripe
- BR31_TS42 BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe
- BR31_TS43 BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed
- BR31_TS44 BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device
- BR31_TS45 BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Magnetic Stripe
- BR31_TS46 BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Magnetic Stripe
- BR31_TS47 BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Manual / Keyed
- BR31_TS48 BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Mobile Commerce Device
- BR31_TS49 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe
- BR31_TS50 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR31_TS51 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed
- BR31_TS52 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR31_TS53 BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe
- BR31_TS54 BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe
- BR31_TS55 BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed
- BR31_TS56 BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device
- BR31_TS57 BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Magnetic Stripe
- BR31_TS58 BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe
- BR31_TS59 BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed
- BR31_TS60 BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device
- BR31_TS61 BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Magnetic Stripe
- BR31_TS62 BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Magnetic Stripe
- BR31_TS63 BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Manual / Keyed
- BR31_TS64 BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Mobile Commerce Device
- BR31_TS65 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe
- BR31_TS66 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR31_TS67 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed
- BR31_TS68 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR31_TS69 BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe
- BR31_TS71 BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed
- BR31_TS72 BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device
- BR31_TS73 BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Magnetic Stripe
- BR31_TS74 BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe
- BR31_TS75 BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed
- BR31_TS77 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe
- BR31_TS78 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR31_TS79 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed
- BR31_TS80 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR31_TS81 BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe
- BR31_TS82 BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe
- BR31_TS83 BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed
- BR31_TS84 BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device
- BR31_TS85 BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Magnetic Stripe
- BR31_TS86 BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe
- BR31_TS87 BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed
- BR31_TS88 BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device
- BR31_TS89 BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Magnetic Stripe
- BR31_TS90 BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Magnetic Stripe
- BR31_TS91 BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Manual / Keyed
- BR31_TS92 BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Mobile Commerce Device
- BR31_TS93 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe
- BR31_TS94 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR31_TS95 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed
- BR31_TS96 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR31_TS97 BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe
- BR31_TS98 BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe
- BR31_TS99 BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed
- BR31_TS100 BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device
- BR31_TS101 BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Magnetic Stripe
- BR31_TS102 BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe
- BR31_TS103 BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed
- BR31_TS104 BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device
- BR31_TS105 BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Magnetic Stripe
- BR31_TS106 BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Magnetic Stripe
- BR31_TS107 BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Manual / Keyed
- BR31_TS108 BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Mobile Commerce Device

## Planned but not generated

- BR31_TS1 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR31_TS1 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR31_TS1 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS1 : TEMPLATE_NOT_FOR_SCENARIO: 47 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS2 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR31_TS2 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR31_TS2 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS2 : TEMPLATE_NOT_FOR_SCENARIO: 54 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS3 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR31_TS3 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR31_TS3 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS3 : TEMPLATE_NOT_FOR_SCENARIO: 53 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS4 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR31_TS4 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR31_TS4 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS4 : TEMPLATE_NOT_FOR_SCENARIO: 55 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS5 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS5 : TEMPLATE_NOT_FOR_SCENARIO: 109 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS6 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS6 : TEMPLATE_NOT_FOR_SCENARIO: 110 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS7 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS7 : TEMPLATE_NOT_FOR_SCENARIO: 109 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS8 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS8 : TEMPLATE_NOT_FOR_SCENARIO: 110 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS9 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR31_TS9 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR31_TS9 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS9 : TEMPLATE_NOT_FOR_SCENARIO: 118 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS10 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR31_TS10 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR31_TS10 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS10 : TEMPLATE_NOT_FOR_SCENARIO: 120 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS11 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR31_TS11 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR31_TS11 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS11 : TEMPLATE_NOT_FOR_SCENARIO: 120 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS12 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR31_TS12 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR31_TS12 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS12 : TEMPLATE_NOT_FOR_SCENARIO: 120 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS13 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR31_TS13 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR31_TS13 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS13 : TEMPLATE_NOT_FOR_SCENARIO: 122 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS14 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR31_TS14 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR31_TS14 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS14 : TEMPLATE_NOT_FOR_SCENARIO: 122 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS15 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR31_TS15 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR31_TS15 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS15 : TEMPLATE_NOT_FOR_SCENARIO: 122 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS16 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR31_TS16 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR31_TS16 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS16 : TEMPLATE_NOT_FOR_SCENARIO: 122 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS17 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR31_TS17 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR31_TS17 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS17 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS18 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR31_TS18 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR31_TS18 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS18 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS19 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR31_TS19 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR31_TS19 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS19 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS20 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR31_TS20 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR31_TS20 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS20 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS21 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR31_TS21 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR31_TS21 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS21 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS22 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR31_TS22 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR31_TS22 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS22 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS23 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR31_TS23 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR31_TS23 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS23 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS24 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR31_TS24 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR31_TS24 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS24 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS25 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR31_TS25 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR31_TS25 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS25 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS26 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR31_TS26 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR31_TS26 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS26 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS27 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR31_TS27 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR31_TS27 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS27 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS28 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR31_TS28 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR31_TS28 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS28 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS29 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR31_TS29 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR31_TS29 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS29 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS30 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR31_TS30 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR31_TS30 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS30 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS31 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR31_TS31 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR31_TS31 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS31 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS32 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR31_TS32 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR31_TS32 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS32 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS65 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR31_TS65 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR31_TS65 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS65 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS66 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR31_TS66 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR31_TS66 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS66 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS67 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR31_TS67 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR31_TS67 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS67 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS68 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR31_TS68 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR31_TS68 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS68 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS69 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR31_TS69 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR31_TS69 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS69 : TEMPLATE_NOT_FOR_SCENARIO: 23 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS70 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR31_TS70 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR31_TS70 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS70 : TEMPLATE_NOT_FOR_SCENARIO: 24 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS71 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR31_TS71 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR31_TS71 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS71 : TEMPLATE_NOT_FOR_SCENARIO: 23 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS72 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR31_TS72 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR31_TS72 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS72 : TEMPLATE_NOT_FOR_SCENARIO: 24 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS73 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR31_TS73 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR31_TS73 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS73 : TEMPLATE_NOT_FOR_SCENARIO: 28 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS74 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR31_TS74 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR31_TS74 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS74 : TEMPLATE_NOT_FOR_SCENARIO: 28 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS75 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR31_TS75 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR31_TS75 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS75 : TEMPLATE_NOT_FOR_SCENARIO: 28 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS76 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR31_TS76 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR31_TS76 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR31_TS76 : TEMPLATE_NOT_FOR_SCENARIO: 28 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR31_TS33 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS34 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS35 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS36 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS37 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS38 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS39 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS40 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS41 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS42 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS43 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS44 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS45 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS46 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS47 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS48 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS49 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS50 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS51 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS52 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS53 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS54 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS55 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS56 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS57 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS58 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS59 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS60 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS61 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS62 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS63 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS64 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS77 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS78 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS79 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS80 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS81 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS82 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS83 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS84 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS85 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS86 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS87 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS88 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS89 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS90 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS91 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS92 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS93 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS94 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS95 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS96 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS97 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS98 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS99 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS100 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS101 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS102 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS103 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS104 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS105 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS106 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS107 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR31_TS108 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)

## Follow-on legs (reversal / void / cancellation ...)

12 of 12 follow-on leg combination(s) run inside a flow test case; 0 not exercised, 0 blocked.

## Coverage gaps (26)

| Kind | Scenario / leg / template | Reason |
|---|---|---|
| scenario_without_test_cases | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-COMDATA_FLEET-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-COMDATA_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-COMDATA_FLEET-RETURN-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |

## Validation findings

- T4_required_segment: TC-010706 step 1: required Segment 102 not populated
- T4_required_segment: TC-010707 step 1: required Segment 102 not populated
- T4_required_segment: TC-010708 step 1: required Segment 102 not populated
- T4_required_segment: TC-010709 step 1: required Segment 102 not populated
- T4_required_segment: TC-010710 step 1: required Segment 102 not populated
- T4_required_segment: TC-010711 step 1: required Segment 102 not populated
- T4_required_segment: TC-010712 step 1: required Segment 102 not populated
- T4_required_segment: TC-010713 step 1: required Segment 102 not populated
- T4_required_segment: TC-010714 step 1: required Segment 102 not populated
- T4_required_segment: TC-010715 step 1: required Segment 102 not populated
- T4_required_segment: TC-010716 step 1: required Segment 102 not populated
- T4_required_segment: TC-010717 step 1: required Segment 102 not populated
- T4_required_segment: TC-010718 step 1: required Segment 102 not populated
- T4_required_segment: TC-010719 step 1: required Segment 102 not populated
- T4_required_segment: TC-010720 step 1: required Segment 102 not populated
- T4_required_segment: TC-010721 step 1: required Segment 102 not populated
- T4_required_segment: TC-010722 step 1: required Segment 102 not populated
- T4_required_segment: TC-010723 step 1: required Segment 102 not populated
- T4_required_segment: TC-010724 step 1: required Segment 102 not populated
- T4_required_segment: TC-010725 step 1: required Segment 102 not populated
- T4_required_segment: TC-010726 step 1: required Segment 102 not populated
- T4_required_segment: TC-010726 step 2: required Segment 102 not populated
- T3_entry_lifecycle: TC-010726 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-010727 step 1: required Segment 102 not populated
- T4_required_segment: TC-010727 step 2: required Segment 102 not populated
- T3_entry_lifecycle: TC-010727 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-010728 step 1: required Segment 102 not populated
- T4_required_segment: TC-010728 step 2: required Segment 102 not populated
- T3_entry_lifecycle: TC-010728 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-010729 step 1: required Segment 102 not populated
- T4_required_segment: TC-010729 step 2: required Segment 102 not populated
- T3_entry_lifecycle: TC-010729 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-010730 step 1: required Segment 102 not populated
- T4_required_segment: TC-010730 step 2: required Segment 102 not populated
- T4_required_segment: TC-010731 step 1: required Segment 102 not populated
- T4_required_segment: TC-010731 step 2: required Segment 102 not populated
- T3_entry_lifecycle: TC-010731 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-010731 step 3: required Segment 102 not populated
- T3_entry_lifecycle: TC-010731 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-010732 step 1: required Segment 102 not populated
- T4_required_segment: TC-010732 step 2: required Segment 102 not populated
- T3_entry_lifecycle: TC-010732 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-010733 step 1: required Segment 102 not populated
- T4_required_segment: TC-010733 step 2: required Segment 102 not populated
- T3_entry_lifecycle: TC-010733 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-010733 step 3: required Segment 102 not populated
- T3_entry_lifecycle: TC-010733 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-010733 step 4: required Segment 102 not populated
- T3_entry_lifecycle: TC-010733 step 4: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-010734 step 1: required Segment 102 not populated
- T4_required_segment: TC-010734 step 2: required Segment 102 not populated
- T3_entry_lifecycle: TC-010734 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-010735 step 1: required Segment 102 not populated
- T4_required_segment: TC-010735 step 2: required Segment 102 not populated
- T3_entry_lifecycle: TC-010735 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-010736 step 1: required Segment 102 not populated
- T4_required_segment: TC-010737 step 1: required Segment 102 not populated
- T4_required_segment: TC-010738 step 1: required Segment 102 not populated
- T4_required_segment: TC-010740 step 1: required Segment 102 not populated
- T4_required_segment: TC-010741 step 1: required Segment 102 not populated
- T4_required_segment: TC-010742 step 1: required Segment 102 not populated
- T4_required_segment: TC-010743 step 1: required Segment 102 not populated
- T4_required_segment: TC-010744 step 1: required Segment 102 not populated
- T4_required_segment: TC-010745 step 1: required Segment 102 not populated
- T4_required_segment: TC-010746 step 1: required Segment 102 not populated
- T4_required_segment: TC-010747 step 1: required Segment 102 not populated
- T4_required_segment: TC-010748 step 1: required Segment 102 not populated
- T4_required_segment: TC-010749 step 1: required Segment 102 not populated
- T4_required_segment: TC-010750 step 1: required Segment 102 not populated
- T4_required_segment: TC-010751 step 1: required Segment 102 not populated
- T4_required_segment: TC-010752 step 1: required Segment 102 not populated
- T4_required_segment: TC-010753 step 1: required Segment 102 not populated
- T4_required_segment: TC-010754 step 1: required Segment 102 not populated
- T4_required_segment: TC-010755 step 1: required Segment 102 not populated
- T4_required_segment: TC-010756 step 1: required Segment 102 not populated
- T4_required_segment: TC-010757 step 1: required Segment 102 not populated
- T4_required_segment: TC-010758 step 1: required Segment 102 not populated
- T4_required_segment: TC-010759 step 1: required Segment 102 not populated
- T4_required_segment: TC-010760 step 1: required Segment 102 not populated
- T4_required_segment: TC-010761 step 1: required Segment 102 not populated
- T4_required_segment: TC-010762 step 1: required Segment 102 not populated
- T4_required_segment: TC-010762 step 2: required Segment 102 not populated
- T4_required_segment: TC-010763 step 1: required Segment 102 not populated
- T4_required_segment: TC-010763 step 2: required Segment 102 not populated
- T4_required_segment: TC-010764 step 1: required Segment 102 not populated
- T4_required_segment: TC-010764 step 2: required Segment 102 not populated
- T4_required_segment: TC-010765 step 1: required Segment 102 not populated
- T4_required_segment: TC-010765 step 2: required Segment 102 not populated
- T4_required_segment: TC-010766 step 1: required Segment 102 not populated
- T4_required_segment: TC-010766 step 2: required Segment 102 not populated
- T4_required_segment: TC-010767 step 1: required Segment 102 not populated
- T4_required_segment: TC-010767 step 2: required Segment 102 not populated
- T4_required_segment: TC-010767 step 3: required Segment 102 not populated
- T4_required_segment: TC-010768 step 1: required Segment 102 not populated
- T4_required_segment: TC-010768 step 2: required Segment 102 not populated
- T4_required_segment: TC-010769 step 1: required Segment 102 not populated
- T4_required_segment: TC-010769 step 2: required Segment 102 not populated
- T4_required_segment: TC-010769 step 3: required Segment 102 not populated
- T4_required_segment: TC-010769 step 4: required Segment 102 not populated
- T4_required_segment: TC-010770 step 1: required Segment 102 not populated
- T4_required_segment: TC-010770 step 2: required Segment 102 not populated
- T4_required_segment: TC-010771 step 1: required Segment 102 not populated
- T4_required_segment: TC-010771 step 2: required Segment 102 not populated
- T4_required_segment: TC-010772 step 1: required Segment 102 not populated
- T4_required_segment: TC-010773 step 1: required Segment 102 not populated
- T4_required_segment: TC-010774 step 1: required Segment 102 not populated
- T4_required_segment: TC-010775 step 1: required Segment 102 not populated
- T4_required_segment: TC-010776 step 1: required Segment 102 not populated
- T4_required_segment: TC-010777 step 1: required Segment 102 not populated
- T4_required_segment: TC-010778 step 1: required Segment 102 not populated
- T4_required_segment: TC-010779 step 1: required Segment 102 not populated
- T4_required_segment: TC-010780 step 1: required Segment 102 not populated
- T4_required_segment: TC-010781 step 1: required Segment 102 not populated
- T4_required_segment: TC-010782 step 1: required Segment 102 not populated
- T4_required_segment: TC-010783 step 1: required Segment 102 not populated
- T4_required_segment: TC-010784 step 1: required Segment 102 not populated
- T4_required_segment: TC-010785 step 1: required Segment 102 not populated
- T4_required_segment: TC-010786 step 1: required Segment 102 not populated
- T4_required_segment: TC-010787 step 1: required Segment 102 not populated
- T4_required_segment: TC-010788 step 1: required Segment 102 not populated
- T4_required_segment: TC-010789 step 1: required Segment 102 not populated
- T4_required_segment: TC-010790 step 1: required Segment 102 not populated
- T4_required_segment: TC-010791 step 1: required Segment 102 not populated
- T4_required_segment: TC-010792 step 1: required Segment 102 not populated
- T4_required_segment: TC-010793 step 1: required Segment 102 not populated
- T4_required_segment: TC-010794 step 1: required Segment 102 not populated
- T4_required_segment: TC-010795 step 1: required Segment 102 not populated
- T4_required_segment: TC-010796 step 1: required Segment 102 not populated
- T4_required_segment: TC-010797 step 1: required Segment 102 not populated
- T4_required_segment: TC-010797 step 2: required Segment 102 not populated
- T4_required_segment: TC-010798 step 1: required Segment 102 not populated
- T4_required_segment: TC-010798 step 2: required Segment 102 not populated
- T4_required_segment: TC-010799 step 1: required Segment 102 not populated
- T4_required_segment: TC-010799 step 2: required Segment 102 not populated
- T4_required_segment: TC-010800 step 1: required Segment 102 not populated
- T4_required_segment: TC-010800 step 2: required Segment 102 not populated
- T4_required_segment: TC-010801 step 1: required Segment 102 not populated
- T4_required_segment: TC-010801 step 2: required Segment 102 not populated
- T4_required_segment: TC-010802 step 1: required Segment 102 not populated
- T4_required_segment: TC-010802 step 2: required Segment 102 not populated
- T4_required_segment: TC-010802 step 3: required Segment 102 not populated
- T4_required_segment: TC-010803 step 1: required Segment 102 not populated
- T4_required_segment: TC-010803 step 2: required Segment 102 not populated
- T4_required_segment: TC-010804 step 1: required Segment 102 not populated
- T4_required_segment: TC-010804 step 2: required Segment 102 not populated
- T4_required_segment: TC-010804 step 3: required Segment 102 not populated
- T4_required_segment: TC-010804 step 4: required Segment 102 not populated
- T4_required_segment: TC-010805 step 1: required Segment 102 not populated
- T4_required_segment: TC-010805 step 2: required Segment 102 not populated
- T4_required_segment: TC-010806 step 1: required Segment 102 not populated
- T4_required_segment: TC-010806 step 2: required Segment 102 not populated
- T4_required_segment: TC-010807 step 1: required Segment 102 not populated
- T4_required_segment: TC-010808 step 1: required Segment 102 not populated
- T4_required_segment: TC-010809 step 1: required Segment 102 not populated
- T4_required_segment: TC-010810 step 1: required Segment 102 not populated
- T4_required_segment: TC-010811 step 1: required Segment 102 not populated
- T4_required_segment: TC-010812 step 1: required Segment 102 not populated
- T4_required_segment: TC-010813 step 1: required Segment 102 not populated
- T4_required_segment: TC-010814 step 1: required Segment 102 not populated
- T4_required_segment: TC-010815 step 1: required Segment 102 not populated
- T4_required_segment: TC-010816 step 1: required Segment 102 not populated
- T4_required_segment: TC-010817 step 1: required Segment 102 not populated
- T4_required_segment: TC-010818 step 1: required Segment 102 not populated
- T4_required_segment: TC-010819 step 1: required Segment 102 not populated
- T4_required_segment: TC-010820 step 1: required Segment 102 not populated
- T4_required_segment: TC-010821 step 1: required Segment 102 not populated
- T4_required_segment: TC-010822 step 1: required Segment 102 not populated
- T4_required_segment: TC-010823 step 1: required Segment 102 not populated
- T4_required_segment: TC-010824 step 1: required Segment 102 not populated
- T4_required_segment: TC-010825 step 1: required Segment 102 not populated
- T4_required_segment: TC-010826 step 1: required Segment 102 not populated
- T4_required_segment: TC-010827 step 1: required Segment 102 not populated
- T4_required_segment: TC-010828 step 1: required Segment 102 not populated
- T4_required_segment: TC-010829 step 1: required Segment 102 not populated
- T4_required_segment: TC-010830 step 1: required Segment 102 not populated
- T4_required_segment: TC-010830 step 2: required Segment 102 not populated
- T4_required_segment: TC-010831 step 1: required Segment 102 not populated
- T4_required_segment: TC-010831 step 2: required Segment 102 not populated
- T4_required_segment: TC-010832 step 1: required Segment 102 not populated
- T4_required_segment: TC-010832 step 2: required Segment 102 not populated
- T4_required_segment: TC-010833 step 1: required Segment 102 not populated
- T4_required_segment: TC-010833 step 2: required Segment 102 not populated
- T4_required_segment: TC-010834 step 1: required Segment 102 not populated
- T4_required_segment: TC-010834 step 2: required Segment 102 not populated
- T4_required_segment: TC-010835 step 1: required Segment 102 not populated
- T4_required_segment: TC-010835 step 2: required Segment 102 not populated
- T4_required_segment: TC-010835 step 3: required Segment 102 not populated
- T4_required_segment: TC-010836 step 1: required Segment 102 not populated
- T4_required_segment: TC-010836 step 2: required Segment 102 not populated
- T4_required_segment: TC-010837 step 1: required Segment 102 not populated
- T4_required_segment: TC-010837 step 2: required Segment 102 not populated
- T4_required_segment: TC-010837 step 3: required Segment 102 not populated
- T4_required_segment: TC-010837 step 4: required Segment 102 not populated
- T4_required_segment: TC-010838 step 1: required Segment 102 not populated
- T4_required_segment: TC-010838 step 2: required Segment 102 not populated
- T4_required_segment: TC-010839 step 1: required Segment 102 not populated
- T4_required_segment: TC-010839 step 2: required Segment 102 not populated
- T4_required_segment: TC-010840 step 1: required Segment 102 not populated
- T4_required_segment: TC-010841 step 1: required Segment 102 not populated
- T4_required_segment: TC-010842 step 1: required Segment 102 not populated
