# Test cases - BR94 BUYPASS ATL105 Voyager Fleet

Build `full-atl105-5a42950022`; mapping status **candidate**; merchants: **placeholder**; catalog `config/transaction_patterns.json` generated-2026-11-13.3.

Transaction-level test cases: each is a business transaction or flow run end to end. The spec's data-element rules are checked inside every step (rule checks); device rules are checkpoints. The test data is the request of each step; the expected response is on the test case, per step.

Naming: BR = `{Platform} {Spec} {Network} {Program}`; scenario = `{BR} {Transaction Category} – {Entry Mode}`; test case = `{BR} {Merchant} {Transaction Category} – {Entry Mode} {flow} → {outcome}`.

## Summary

| Measure | Value |
|---|---|
| Scenarios | 154 |
| Test cases | 288 |
| By status | pending_sme: 288 |
| By polarity | Positive: 255, Negative: 33 |
| Verification | PASS: 288 |
| Verification level | PASS_WITH_ADVISORIES: 288 (PASS_WITH_ADVISORIES = no rule violated, but some constraints are not verifiable by the producer) |
| Response code tiers | FLAG: 199, ASSERT: 71, INFER: 18 |
| Scenarios with test cases | 24 / 154 |
| Validation | 25 finding(s) |

## By type

| Type | Test cases |
|---|---|
| happy_path Happy path | 68 |
| valid_flow Valid flow | 74 |
| fault_recovery Fault / recovery | 14 |
| idempotency_retry Idempotency / duplicate / retry | 7 |
| running_total Running total / state | 42 |
| pairwise Interaction (pairwise) | 4 |
| response_check Response / oracle check | 33 |
| decision_table Decision table | 34 |
| single_rule_broken Single rule broken | 12 |

## BR94 BUYPASS ATL105 Voyager Fleet


### BR94_TS1 BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR94_TS1_TC1 | TC-025388 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined | single_rule_broken | EMV Financial Transaction Request | 1 (FLAG) | pending_sme |
| BR94_TS1_TC2 | TC-025009 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR94_TS1_TC3 | TC-025012 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR94_TS1_TC4 | TC-025013 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR94_TS1_TC5 | TC-025014 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR94_TS1_TC6 | TC-025015 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR94_TS1_TC7 | TC-025016 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR94_TS1_TC8 | TC-025017 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR94_TS1_TC9 | TC-025018 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR94_TS1_TC10 | TC-025019 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR94_TS1_TC11 | TC-025020 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture on a POS terminal with offline pin → approved (to confirm) | pairwise | 0 | 1: 0 (FLAG) | pending_sme |

### BR94_TS2 BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR94_TS2_TC1 | TC-025387 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Terminal Identifier one byte over its documented maximum length (22) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR94_TS2_TC2 | TC-025023 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR94_TS2_TC3 | TC-025025 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR94_TS2_TC4 | TC-025026 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR94_TS2_TC5 | TC-025027 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR94_TS2_TC6 | TC-025028 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR94_TS2_TC7 | TC-025029 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR94_TS2_TC8 | TC-025030 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR94_TS2_TC9 | TC-025031 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR94_TS2_TC10 | TC-025032 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR94_TS2_TC11 | TC-025033 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture on a POS terminal with offline pin → approved (to confirm) | pairwise | 0 | 1: 0 (FLAG) | pending_sme |

### BR94_TS3 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR94_TS3_TC1 | TC-025036 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR94_TS3_TC2 | TC-025039 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR94_TS3_TC3 | TC-025040 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR94_TS3_TC4 | TC-025041 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR94_TS3_TC5 | TC-025042 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR94_TS3_TC6 | TC-025043 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR94_TS3_TC7 | TC-025044 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR94_TS3_TC8 | TC-025045 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR94_TS3_TC9 | TC-025046 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR94_TS4 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR94_TS4_TC1 | TC-025048 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS4_TC2 | TC-025050 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS4_TC3 | TC-025051 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS4_TC4 | TC-025052 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR94_TS4_TC5 | TC-025053 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS4_TC6 | TC-025054 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR94_TS4_TC7 | TC-025055 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR94_TS4_TC8 | TC-025056 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR94_TS4_TC9 | TC-025057 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS4_TC10 | TC-025059 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR94_TS5 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR94_TS5_TC1 | TC-025060 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS5_TC2 | TC-025063 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS5_TC3 | TC-025064 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS5_TC4 | TC-025065 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR94_TS5_TC5 | TC-025066 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS5_TC6 | TC-025067 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR94_TS5_TC7 | TC-025068 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR94_TS5_TC8 | TC-025069 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR94_TS5_TC9 | TC-025070 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS5_TC10 | TC-025071 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR94_TS6 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR94_TS6_TC1 | TC-025072 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS6_TC2 | TC-025074 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS6_TC3 | TC-025075 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS6_TC4 | TC-025076 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR94_TS6_TC5 | TC-025077 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS6_TC6 | TC-025078 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR94_TS6_TC7 | TC-025079 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR94_TS6_TC8 | TC-025080 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR94_TS6_TC9 | TC-025081 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS6_TC10 | TC-025082 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR94_TS7 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR94_TS7_TC1 | TC-025083 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS7_TC2 | TC-025085 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS7_TC3 | TC-025086 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS7_TC4 | TC-025087 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR94_TS7_TC5 | TC-025088 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS7_TC6 | TC-025089 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR94_TS7_TC7 | TC-025090 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR94_TS7_TC8 | TC-025091 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR94_TS7_TC9 | TC-025092 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS7_TC10 | TC-025093 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR94_TS8 BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR94_TS8_TC1 | TC-025381 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only Product Code one byte over its documented maximum length (3) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR94_TS8_TC2 | TC-025094 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR94_TS8_TC3 | TC-025096 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR94_TS8_TC4 | TC-025097 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Partial Approval Indicator Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR94_TS8_TC5 | TC-025098 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Card Acceptor Terminal Identifier Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR94_TS8_TC6 | TC-025099 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Customer Name → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR94_TS8_TC7 | TC-025101 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Fraud Enhanced Data → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR94_TS8_TC8 | TC-025102 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Cardholder Language → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR94_TS8_TC9 | TC-025107 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (US / Canada terminal with the table sent (not validated)) → approved (to confirm) | decision_table | 3 | 1: 2 (FLAG) | pending_sme |
| BR94_TS8_TC10 | TC-025108 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with avs = true → approved (to confirm) | decision_table | 3 | 1: 3 (FLAG) | pending_sme |
| BR94_TS8_TC11 | TC-025109 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with cvm = offline_pin → approved | decision_table | 3 | 1: 2 (ASSERT) | pending_sme |
| BR94_TS8_TC12 | TC-025110 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with cvm = online_pin → approved | decision_table | 3 | 1: 2 (ASSERT) | pending_sme |
| BR94_TS8_TC13 | TC-025111 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (final-amount transaction with the table sent) → issuer_decides | decision_table | 3 | 1: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR94_TS8_TC14 | TC-025112 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Fleet Data Segment sent → approved | decision_table | 3 | 1: 2 (ASSERT) | pending_sme |
| BR94_TS8_TC15 | TC-025116 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (terminal state code 00 with the table sent) → approved | decision_table | 3 | 1: 2 (ASSERT) | pending_sme |
| BR94_TS8_TC16 | TC-025117 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (terminal state code 00 without the table) → declined (to confirm) | decision_table | 3 | 1: 1 (FLAG) | pending_sme |
| BR94_TS8_TC17 | TC-025118 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR94_TS8_TC18 | TC-025119 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR94_TS8_TC19 | TC-025120 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR94_TS8_TC20 | TC-025121 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR94_TS8_TC21 | TC-025122 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR94_TS8_TC22 | TC-025123 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR94_TS8_TC23 | TC-025124 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR94_TS8_TC24 | TC-025125 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR94_TS8_TC25 | TC-025126 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR94_TS8_TC26 | TC-025127 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR94_TS8_TC27 | TC-025129 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR94_TS8_TC28 | TC-025131 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Universal Unique Identifier, response table checked → approved | response_check | 3 | 1: 2 (ASSERT) | pending_sme |
| BR94_TS8_TC29 | TC-025133 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with CVV Information (match), result returned → approved | response_check | 3 | 1: 2 (ASSERT) | pending_sme |
| BR94_TS8_TC30 | TC-025134 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME | happy_path | 6 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS8_TC31 | TC-025135 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Authorization Only (support to confirm) → outcome awaits SME | happy_path | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS8_TC32 | TC-025136 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Cancellation (support to confirm) → outcome awaits SME | happy_path | S | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS8_TC33 | TC-025137 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Balance Inquiry (support to confirm) → outcome awaits SME | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS8_TC34 | TC-025138 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Account Verification (support to confirm) → outcome awaits SME | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR94_TS9 BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR94_TS9_TC1 | TC-025380 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only Product Code contains a character outside its character type (N) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR94_TS9_TC2 | TC-025139 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR94_TS9_TC3 | TC-025141 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR94_TS9_TC4 | TC-025142 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Partial Approval Indicator Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR94_TS9_TC5 | TC-025143 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Card Acceptor Terminal Identifier Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR94_TS9_TC6 | TC-025144 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Customer Name → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR94_TS9_TC7 | TC-025146 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Fraud Enhanced Data → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR94_TS9_TC8 | TC-025147 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Cardholder Language → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR94_TS9_TC9 | TC-025152 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with avs = true → approved (to confirm) | decision_table | 3 | 1: 3 (FLAG) | pending_sme |
| BR94_TS9_TC10 | TC-025153 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with cvm = offline_pin → approved | decision_table | 3 | 1: 2 (ASSERT) | pending_sme |
| BR94_TS9_TC11 | TC-025154 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with cvm = online_pin → approved | decision_table | 3 | 1: 2 (ASSERT) | pending_sme |
| BR94_TS9_TC12 | TC-025155 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Fleet Data Segment sent → approved | decision_table | 3 | 1: 2 (ASSERT) | pending_sme |
| BR94_TS9_TC13 | TC-025159 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR94_TS9_TC14 | TC-025160 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR94_TS9_TC15 | TC-025161 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR94_TS9_TC16 | TC-025162 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR94_TS9_TC17 | TC-025163 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR94_TS9_TC18 | TC-025164 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR94_TS9_TC19 | TC-025165 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR94_TS9_TC20 | TC-025166 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR94_TS9_TC21 | TC-025167 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR94_TS9_TC22 | TC-025168 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR94_TS9_TC23 | TC-025170 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR94_TS9_TC24 | TC-025172 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Universal Unique Identifier, response table checked → approved | response_check | 3 | 1: 2 (ASSERT) | pending_sme |
| BR94_TS9_TC25 | TC-025174 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with CVV Information (match), result returned → approved | response_check | 3 | 1: 2 (ASSERT) | pending_sme |

### BR94_TS10 BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR94_TS10_TC1 | TC-025175 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR94_TS10_TC2 | TC-025177 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR94_TS10_TC3 | TC-025178 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Partial Approval Indicator Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR94_TS10_TC4 | TC-025179 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR94_TS10_TC5 | TC-025180 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Customer Name → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR94_TS10_TC6 | TC-025182 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR94_TS10_TC7 | TC-025183 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Cardholder Language → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR94_TS10_TC8 | TC-025188 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved (to confirm) | decision_table | 3 | 1: 3 (FLAG) | pending_sme |
| BR94_TS10_TC9 | TC-025189 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = offline_pin → approved | decision_table | 3 | 1: 2 (ASSERT) | pending_sme |
| BR94_TS10_TC10 | TC-025190 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = online_pin → approved | decision_table | 3 | 1: 2 (ASSERT) | pending_sme |
| BR94_TS10_TC11 | TC-025191 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved | decision_table | 3 | 1: 2 (ASSERT) | pending_sme |
| BR94_TS10_TC12 | TC-025194 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR94_TS10_TC13 | TC-025195 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR94_TS10_TC14 | TC-025196 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR94_TS10_TC15 | TC-025197 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR94_TS10_TC16 | TC-025198 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR94_TS10_TC17 | TC-025199 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR94_TS10_TC18 | TC-025200 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR94_TS10_TC19 | TC-025201 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR94_TS10_TC20 | TC-025203 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR94_TS10_TC21 | TC-025205 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved | response_check | 3 | 1: 2 (ASSERT) | pending_sme |
| BR94_TS10_TC22 | TC-025207 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved | response_check | 3 | 1: 2 (ASSERT) | pending_sme |

### BR94_TS11 BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR94_TS11_TC1 | TC-025208 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS11_TC2 | TC-025210 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS11_TC3 | TC-025211 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Partial Approval Indicator Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS11_TC4 | TC-025212 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS11_TC5 | TC-025213 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Customer Name → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS11_TC6 | TC-025215 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS11_TC7 | TC-025216 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Cardholder Language → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS11_TC8 | TC-025221 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved (to confirm) (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS11_TC9 | TC-025222 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = offline_pin → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS11_TC10 | TC-025223 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = online_pin → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS11_TC11 | TC-025224 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS11_TC12 | TC-025227 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS11_TC13 | TC-025228 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR94_TS11_TC14 | TC-025229 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR94_TS11_TC15 | TC-025230 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS11_TC16 | TC-025231 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS11_TC17 | TC-025232 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 3 -> 3 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS11_TC18 | TC-025233 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR94_TS11_TC19 | TC-025234 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS11_TC20 | TC-025236 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS11_TC21 | TC-025237 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS11_TC22 | TC-025238 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS11_TC23 | TC-025240 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR94_TS12 BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR94_TS12_TC1 | TC-025241 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS12_TC2 | TC-025243 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS12_TC3 | TC-025244 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Partial Approval Indicator Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS12_TC4 | TC-025245 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS12_TC5 | TC-025246 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Customer Name → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS12_TC6 | TC-025248 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fraud Enhanced Data → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS12_TC7 | TC-025249 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Cardholder Language → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS12_TC8 | TC-025254 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with avs = true → approved (to confirm) (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS12_TC9 | TC-025255 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = offline_pin → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS12_TC10 | TC-025256 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = online_pin → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS12_TC11 | TC-025257 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fleet Data Segment sent → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS12_TC12 | TC-025260 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with track = 1 → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS12_TC13 | TC-025261 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS12_TC14 | TC-025262 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR94_TS12_TC15 | TC-025263 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR94_TS12_TC16 | TC-025264 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS12_TC17 | TC-025265 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS12_TC18 | TC-025266 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 3 -> 3 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS12_TC19 | TC-025267 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR94_TS12_TC20 | TC-025268 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS12_TC21 | TC-025270 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS12_TC22 | TC-025271 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS12_TC23 | TC-025272 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS12_TC24 | TC-025274 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with CVV Information (match), result returned → approved (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR94_TS13 BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR94_TS13_TC1 | TC-025275 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS13_TC2 | TC-025277 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS13_TC3 | TC-025278 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Partial Approval Indicator Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS13_TC4 | TC-025279 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS13_TC5 | TC-025280 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Customer Name → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS13_TC6 | TC-025282 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Fraud Enhanced Data → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS13_TC7 | TC-025283 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Cardholder Language → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS13_TC8 | TC-025288 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with avs = true → approved (to confirm) (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS13_TC9 | TC-025289 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with cvm = offline_pin → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS13_TC10 | TC-025290 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with cvm = online_pin → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS13_TC11 | TC-025291 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Fleet Data Segment sent → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS13_TC12 | TC-025294 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS13_TC13 | TC-025295 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR94_TS13_TC14 | TC-025296 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR94_TS13_TC15 | TC-025297 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS13_TC16 | TC-025298 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS13_TC17 | TC-025299 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 3 -> 3 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS13_TC18 | TC-025300 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR94_TS13_TC19 | TC-025301 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS13_TC20 | TC-025303 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS13_TC21 | TC-025304 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS13_TC22 | TC-025305 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS13_TC23 | TC-025307 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with CVV Information (match), result returned → approved (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR94_TS14 BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR94_TS14_TC1 | TC-025308 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS14_TC2 | TC-025310 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS14_TC3 | TC-025311 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Partial Approval Indicator Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS14_TC4 | TC-025312 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS14_TC5 | TC-025313 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Customer Name → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS14_TC6 | TC-025315 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fraud Enhanced Data → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS14_TC7 | TC-025316 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Cardholder Language → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS14_TC8 | TC-025321 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with avs = true → approved (to confirm) (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS14_TC9 | TC-025322 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = offline_pin → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS14_TC10 | TC-025323 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = online_pin → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS14_TC11 | TC-025324 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fleet Data Segment sent → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS14_TC12 | TC-025327 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS14_TC13 | TC-025328 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS14_TC14 | TC-025329 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR94_TS14_TC15 | TC-025330 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR94_TS14_TC16 | TC-025331 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS14_TC17 | TC-025332 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS14_TC18 | TC-025333 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 3 -> 3 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS14_TC19 | TC-025334 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR94_TS14_TC20 | TC-025335 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS14_TC21 | TC-025337 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS14_TC22 | TC-025338 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS14_TC23 | TC-025339 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS14_TC24 | TC-025341 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with CVV Information (match), result returned → approved (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR94_TS15 BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR94_TS15_TC1 | TC-025382 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return Required field Account Number omitted → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR94_TS15_TC2 | TC-025389 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return Approval Number contains a character outside its character type (AN) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR94_TS15_TC3 | TC-025386 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return EMV Card Sequence Number value not in its documented valid values → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR94_TS15_TC4 | TC-025342 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR94_TS15_TC5 | TC-025343 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved | valid_flow | 7 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR94_TS15_TC6 | TC-025344 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved | valid_flow | 7 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR94_TS15_TC7 | TC-025345 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR94_TS15_TC8 | TC-025346 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm) | pairwise | 7 | 1: 0 (FLAG) | pending_sme |
| BR94_TS15_TC9 | TC-025348 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm) | single_rule_broken | 7 -> U | 1: 0 (ASSERT) ; 2: 1 (FLAG) | pending_sme |

### BR94_TS16 BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR94_TS16_TC1 | TC-025349 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR94_TS16_TC2 | TC-025350 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved | valid_flow | 7 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR94_TS16_TC3 | TC-025351 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved | valid_flow | 7 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR94_TS16_TC4 | TC-025352 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR94_TS16_TC5 | TC-025353 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm) | pairwise | 7 | 1: 0 (FLAG) | pending_sme |

### BR94_TS17 BUYPASS ATL105 Voyager Fleet Merchandise Return – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR94_TS17_TC1 | TC-025355 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR94_TS17_TC2 | TC-025356 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved | valid_flow | 7 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR94_TS17_TC3 | TC-025357 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved | valid_flow | 7 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR94_TS17_TC4 | TC-025358 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR94_TS18 BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR94_TS18_TC1 | TC-025360 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS18_TC2 | TC-025361 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS18_TC3 | TC-025362 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS18_TC4 | TC-025363 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS18_TC5 | TC-025364 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR94_TS19 BUYPASS ATL105 Voyager Fleet Merchandise Return – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR94_TS19_TC1 | TC-025365 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS19_TC2 | TC-025366 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS19_TC3 | TC-025367 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS19_TC4 | TC-025368 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS19_TC5 | TC-025369 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR94_TS20 BUYPASS ATL105 Voyager Fleet Merchandise Return – Chip Fallback (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR94_TS20_TC1 | TC-025370 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS20_TC2 | TC-025371 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS20_TC3 | TC-025372 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS20_TC4 | TC-025373 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS20_TC5 | TC-025374 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR94_TS21 BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR94_TS21_TC1 | TC-025375 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR94_TS21_TC2 | TC-025376 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS21_TC3 | TC-025377 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS21_TC4 | TC-025378 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR94_TS21_TC5 | TC-025379 | BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR94_TS92 BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR94_TS92_TC1 | TC-025384 | BUYPASS ATL105 Voyager Fleet SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Driver/Identification Number one byte over its documented maximum length (10) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR94_TS92_TC2 | TC-025390 | BUYPASS ATL105 Voyager Fleet SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Payment Tender Type sent empty → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |

### BR94_TS93 BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR94_TS93_TC1 | TC-025383 | BUYPASS ATL105 Voyager Fleet SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Driver/Identification Number contains a character outside its character type (N) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |

### BR94_TS106 BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR94_TS106_TC1 | TC-025385 | BUYPASS ATL105 Voyager Fleet SAMPLE Petroleum POS EMV Contact Chip Merchandise Return Required field Product Code sent empty → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |

## Scenarios without test cases

- BR94_TS22 BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip
- BR94_TS23 BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip
- BR94_TS24 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe
- BR94_TS25 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR94_TS26 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed
- BR94_TS27 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback
- BR94_TS28 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR94_TS29 BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip
- BR94_TS30 BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip
- BR94_TS31 BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe
- BR94_TS32 BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe
- BR94_TS33 BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed
- BR94_TS34 BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback
- BR94_TS35 BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device
- BR94_TS36 BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip
- BR94_TS37 BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip
- BR94_TS38 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe
- BR94_TS39 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR94_TS40 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed
- BR94_TS41 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback
- BR94_TS42 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR94_TS43 BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contact Chip
- BR94_TS44 BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contactless Chip
- BR94_TS45 BUYPASS ATL105 Voyager Fleet Merchandise Return – Magnetic Stripe
- BR94_TS46 BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Magnetic Stripe
- BR94_TS47 BUYPASS ATL105 Voyager Fleet Merchandise Return – Manual / Keyed
- BR94_TS48 BUYPASS ATL105 Voyager Fleet Merchandise Return – Chip Fallback
- BR94_TS49 BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Mobile Commerce Device
- BR94_TS50 BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip
- BR94_TS51 BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip
- BR94_TS52 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe
- BR94_TS53 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR94_TS54 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed
- BR94_TS55 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback
- BR94_TS56 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR94_TS57 BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip
- BR94_TS58 BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip
- BR94_TS59 BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe
- BR94_TS60 BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe
- BR94_TS61 BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed
- BR94_TS62 BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback
- BR94_TS63 BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device
- BR94_TS64 BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contact Chip
- BR94_TS65 BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contactless Chip
- BR94_TS66 BUYPASS ATL105 Voyager Fleet Merchandise Return – Magnetic Stripe
- BR94_TS67 BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Magnetic Stripe
- BR94_TS68 BUYPASS ATL105 Voyager Fleet Merchandise Return – Manual / Keyed
- BR94_TS69 BUYPASS ATL105 Voyager Fleet Merchandise Return – Chip Fallback
- BR94_TS70 BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Mobile Commerce Device
- BR94_TS71 BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip
- BR94_TS72 BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip
- BR94_TS73 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe
- BR94_TS74 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR94_TS75 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed
- BR94_TS76 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback
- BR94_TS77 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR94_TS78 BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip
- BR94_TS79 BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip
- BR94_TS80 BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe
- BR94_TS81 BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe
- BR94_TS82 BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed
- BR94_TS83 BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback
- BR94_TS84 BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device
- BR94_TS85 BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contact Chip
- BR94_TS86 BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contactless Chip
- BR94_TS87 BUYPASS ATL105 Voyager Fleet Merchandise Return – Magnetic Stripe
- BR94_TS88 BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Magnetic Stripe
- BR94_TS89 BUYPASS ATL105 Voyager Fleet Merchandise Return – Manual / Keyed
- BR94_TS90 BUYPASS ATL105 Voyager Fleet Merchandise Return – Chip Fallback
- BR94_TS91 BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Mobile Commerce Device
- BR94_TS94 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe
- BR94_TS95 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR94_TS96 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed
- BR94_TS97 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback
- BR94_TS98 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR94_TS99 BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip
- BR94_TS100 BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip
- BR94_TS101 BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe
- BR94_TS102 BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe
- BR94_TS103 BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed
- BR94_TS104 BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback
- BR94_TS105 BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device
- BR94_TS107 BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contactless Chip
- BR94_TS108 BUYPASS ATL105 Voyager Fleet Merchandise Return – Magnetic Stripe
- BR94_TS109 BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Magnetic Stripe
- BR94_TS110 BUYPASS ATL105 Voyager Fleet Merchandise Return – Manual / Keyed
- BR94_TS111 BUYPASS ATL105 Voyager Fleet Merchandise Return – Chip Fallback
- BR94_TS112 BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Mobile Commerce Device
- BR94_TS113 BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip
- BR94_TS114 BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip
- BR94_TS115 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe
- BR94_TS116 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR94_TS117 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed
- BR94_TS118 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback
- BR94_TS119 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR94_TS120 BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip
- BR94_TS121 BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip
- BR94_TS122 BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe
- BR94_TS123 BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe
- BR94_TS124 BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed
- BR94_TS125 BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback
- BR94_TS126 BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device
- BR94_TS127 BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contact Chip
- BR94_TS128 BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contactless Chip
- BR94_TS129 BUYPASS ATL105 Voyager Fleet Merchandise Return – Magnetic Stripe
- BR94_TS130 BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Magnetic Stripe
- BR94_TS131 BUYPASS ATL105 Voyager Fleet Merchandise Return – Manual / Keyed
- BR94_TS132 BUYPASS ATL105 Voyager Fleet Merchandise Return – Chip Fallback
- BR94_TS133 BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Mobile Commerce Device
- BR94_TS134 BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip
- BR94_TS135 BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip
- BR94_TS136 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe
- BR94_TS137 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR94_TS138 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed
- BR94_TS139 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback
- BR94_TS140 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR94_TS141 BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip
- BR94_TS142 BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip
- BR94_TS143 BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe
- BR94_TS144 BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe
- BR94_TS145 BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed
- BR94_TS146 BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback
- BR94_TS147 BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device
- BR94_TS148 BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contact Chip
- BR94_TS149 BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contactless Chip
- BR94_TS150 BUYPASS ATL105 Voyager Fleet Merchandise Return – Magnetic Stripe
- BR94_TS151 BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Magnetic Stripe
- BR94_TS152 BUYPASS ATL105 Voyager Fleet Merchandise Return – Manual / Keyed
- BR94_TS153 BUYPASS ATL105 Voyager Fleet Merchandise Return – Chip Fallback
- BR94_TS154 BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Mobile Commerce Device

## Planned but not generated

- BR94_TS1 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR94_TS1 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR94_TS1 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS1 : TEMPLATE_NOT_FOR_SCENARIO: 100 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS2 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR94_TS2 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR94_TS2 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS2 : TEMPLATE_NOT_FOR_SCENARIO: 101 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS3 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR94_TS3 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR94_TS3 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS3 : TEMPLATE_NOT_FOR_SCENARIO: 102 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS4 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR94_TS4 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR94_TS4 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS4 : TEMPLATE_NOT_FOR_SCENARIO: 102 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS5 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR94_TS5 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR94_TS5 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS5 : TEMPLATE_NOT_FOR_SCENARIO: 102 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS6 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR94_TS6 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR94_TS6 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS6 : TEMPLATE_NOT_FOR_SCENARIO: 103 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS7 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR94_TS7 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR94_TS7 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS7 : TEMPLATE_NOT_FOR_SCENARIO: 103 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS8 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS8 : TEMPLATE_NOT_FOR_SCENARIO: 38 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS9 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS9 : TEMPLATE_NOT_FOR_SCENARIO: 50 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS10 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS10 : TEMPLATE_NOT_FOR_SCENARIO: 54 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS11 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS11 : TEMPLATE_NOT_FOR_SCENARIO: 55 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS12 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS12 : TEMPLATE_NOT_FOR_SCENARIO: 54 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS13 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS13 : TEMPLATE_NOT_FOR_SCENARIO: 54 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS14 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS14 : TEMPLATE_NOT_FOR_SCENARIO: 55 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS15 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR94_TS15 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR94_TS15 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS15 : TEMPLATE_NOT_FOR_SCENARIO: 111 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS16 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR94_TS16 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR94_TS16 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS16 : TEMPLATE_NOT_FOR_SCENARIO: 113 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS17 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR94_TS17 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR94_TS17 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS17 : TEMPLATE_NOT_FOR_SCENARIO: 114 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS18 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR94_TS18 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR94_TS18 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS18 : TEMPLATE_NOT_FOR_SCENARIO: 114 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS19 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR94_TS19 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR94_TS19 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS19 : TEMPLATE_NOT_FOR_SCENARIO: 114 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS20 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR94_TS20 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR94_TS20 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS20 : TEMPLATE_NOT_FOR_SCENARIO: 114 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS21 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR94_TS21 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR94_TS21 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS21 : TEMPLATE_NOT_FOR_SCENARIO: 114 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS22 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR94_TS22 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR94_TS22 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS22 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS23 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR94_TS23 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR94_TS23 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS23 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS24 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR94_TS24 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR94_TS24 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS24 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS25 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR94_TS25 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR94_TS25 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS25 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS26 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR94_TS26 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR94_TS26 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS26 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS27 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR94_TS27 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR94_TS27 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS27 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS28 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR94_TS28 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR94_TS28 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS28 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS29 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR94_TS29 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR94_TS29 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS29 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS30 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR94_TS30 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR94_TS30 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS30 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS31 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR94_TS31 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR94_TS31 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS31 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS32 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR94_TS32 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR94_TS32 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS32 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS33 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR94_TS33 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR94_TS33 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS33 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS34 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR94_TS34 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR94_TS34 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS34 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS35 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR94_TS35 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR94_TS35 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS35 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS36 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR94_TS36 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR94_TS36 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS36 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS37 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR94_TS37 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR94_TS37 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS37 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS38 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR94_TS38 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR94_TS38 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS38 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS39 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR94_TS39 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR94_TS39 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS39 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS40 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR94_TS40 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR94_TS40 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS40 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS41 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR94_TS41 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR94_TS41 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS41 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS42 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR94_TS42 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR94_TS42 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS42 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS43 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR94_TS43 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR94_TS43 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS43 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS44 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR94_TS44 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR94_TS44 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS44 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS45 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR94_TS45 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR94_TS45 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS45 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS46 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR94_TS46 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR94_TS46 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS46 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS47 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR94_TS47 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR94_TS47 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS47 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS48 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR94_TS48 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR94_TS48 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS48 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS49 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR94_TS49 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR94_TS49 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS49 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS92 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS92 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS92 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS92 : TEMPLATE_NOT_FOR_SCENARIO: 22 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS93 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS93 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS93 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS93 : TEMPLATE_NOT_FOR_SCENARIO: 23 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS94 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS94 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS94 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS94 : TEMPLATE_NOT_FOR_SCENARIO: 22 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS95 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS95 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS95 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS95 : TEMPLATE_NOT_FOR_SCENARIO: 23 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS96 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS96 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS96 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS96 : TEMPLATE_NOT_FOR_SCENARIO: 22 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS97 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS97 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS97 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS97 : TEMPLATE_NOT_FOR_SCENARIO: 23 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS98 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS98 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS98 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS98 : TEMPLATE_NOT_FOR_SCENARIO: 23 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS99 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS99 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS99 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS99 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS100 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS100 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS100 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS100 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS101 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS101 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS101 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS101 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS102 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS102 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS102 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS102 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS103 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS103 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS103 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS103 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS104 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS104 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS104 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS104 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS105 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS105 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS105 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS105 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS106 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS106 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS106 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS106 : TEMPLATE_NOT_FOR_SCENARIO: 27 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS107 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS107 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS107 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS107 : TEMPLATE_NOT_FOR_SCENARIO: 27 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS108 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS108 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS108 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS108 : TEMPLATE_NOT_FOR_SCENARIO: 27 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS109 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS109 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS109 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS109 : TEMPLATE_NOT_FOR_SCENARIO: 27 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS110 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS110 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS110 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS110 : TEMPLATE_NOT_FOR_SCENARIO: 27 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS111 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS111 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS111 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS111 : TEMPLATE_NOT_FOR_SCENARIO: 27 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS112 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS112 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR94_TS112 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR94_TS112 : TEMPLATE_NOT_FOR_SCENARIO: 27 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR94_TS50 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS51 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS52 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS53 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS54 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS55 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS56 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS57 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS58 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS59 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS60 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS61 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS62 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS63 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS64 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS65 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS66 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS67 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS68 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS69 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS70 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS71 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS72 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS73 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS74 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS75 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS76 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS77 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS78 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS79 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS80 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS81 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS82 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS83 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS84 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS85 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS86 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS87 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS88 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS89 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS90 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS91 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS113 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS114 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS115 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS116 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS117 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS118 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS119 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS120 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS121 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS122 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS123 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS124 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS125 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS126 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS127 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS128 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS129 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS130 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS131 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS132 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS133 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS134 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS135 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS136 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS137 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS138 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS139 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS140 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS141 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS142 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS143 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS144 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS145 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS146 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS147 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS148 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS149 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS150 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS151 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS152 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS153 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS154 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR94_TS99 G-DT-747d30bf04: RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies is disputed (an SME question)
- BR94_TS100 G-DT-747d30bf04: RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies is disputed (an SME question)
- BR94_TS101 G-DT-747d30bf04: RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies is disputed (an SME question)
- BR94_TS102 G-DT-747d30bf04: RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies is disputed (an SME question)
- BR94_TS103 G-DT-747d30bf04: RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies is disputed (an SME question)
- BR94_TS104 G-DT-747d30bf04: RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies is disputed (an SME question)
- BR94_TS105 G-DT-747d30bf04: RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies is disputed (an SME question)

## Follow-on legs (reversal / void / cancellation ...)

14 of 14 follow-on leg combination(s) run inside a flow test case; 0 not exercised, 0 blocked.

## Coverage gaps (46)

| Kind | Scenario / leg / template | Reason |
|---|---|---|
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-RETURN-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-PURCHASE-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-RETURN-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |

## Validation findings

- T3_entry_lifecycle: TC-025039 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025040 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025041 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025041 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025042 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025043 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025043 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025043 step 4: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025044 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025045 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025194 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025195 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025195 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025196 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025196 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025197 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025198 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025200 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025203 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-025327 step 1: required Segment 123 not populated
- T3_entry_lifecycle: TC-025356 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025357 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- no_baseline: scenario TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED (BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip) has test cases but no positive baseline
- no_baseline: scenario TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED (BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip) has test cases but no positive baseline
- no_baseline: scenario TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED (BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contact Chip) has test cases but no positive baseline
