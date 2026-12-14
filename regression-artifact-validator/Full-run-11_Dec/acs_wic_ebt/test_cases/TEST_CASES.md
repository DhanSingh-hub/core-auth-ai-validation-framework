# Test cases - BR87 BUYPASS ATL105 ACS WIC EBT

Build `full-atl105-6d05e5b40d`; mapping status **candidate**; merchants: **placeholder**; catalog `config/transaction_patterns.json` generated-2026-11-13.3.

Transaction-level test cases: each is a business transaction or flow run end to end. The spec's data-element rules are checked inside every step (rule checks); device rules are checkpoints. The test data is the request of each step; the expected response is on the test case, per step.

Naming: BR = `{Platform} {Spec} {Network} {Program}`; scenario = `{BR} {Transaction Category} – {Entry Mode}`; test case = `{BR} {Merchant} {Transaction Category} – {Entry Mode} {flow} → {outcome}`.

## Summary

| Measure | Value |
|---|---|
| Scenarios | 112 |
| Test cases | 183 |
| By status | blocked_verification: 183 |
| By polarity | Positive: 162, Negative: 21 |
| Verification | REJECTED_FINAL: 183 |
| Verification level | REJECTED_FINAL: 183 (PASS_WITH_ADVISORIES = no rule violated, but some constraints are not verifiable by the producer) |
| Response code tiers | FLAG: 151, ASSERT: 21, INFER: 11 |
| Scenarios with test cases | 16 / 112 |
| Validation | 27 finding(s) |

## By type

| Type | Test cases |
|---|---|
| happy_path Happy path | 43 |
| decision_table Decision table | 16 |
| valid_flow Valid flow | 48 |
| fault_recovery Fault / recovery | 8 |
| idempotency_retry Idempotency / duplicate / retry | 4 |
| running_total Running total / state | 36 |
| response_check Response / oracle check | 24 |
| invalid_transition Invalid state transition | 4 |

## BR87 BUYPASS ATL105 ACS WIC EBT


### BR87_TS1 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR87_TS1_TC1 | TC-023200 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | blocked_verification |
| BR87_TS1_TC2 | TC-023202 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | blocked_verification |
| BR87_TS1_TC3 | TC-023203 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | blocked_verification |
| BR87_TS1_TC4 | TC-023204 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | blocked_verification |
| BR87_TS1_TC5 | TC-023206 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | blocked_verification |
| BR87_TS1_TC6 | TC-023207 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | blocked_verification |
| BR87_TS1_TC7 | TC-023211 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR87_TS1_TC8 | TC-023212 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | blocked_verification |
| BR87_TS1_TC9 | TC-023213 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | blocked_verification |
| BR87_TS1_TC10 | TC-023214 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | blocked_verification |
| BR87_TS1_TC11 | TC-023215 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved | decision_table | 0 | 1: 0 (ASSERT) | blocked_verification |
| BR87_TS1_TC12 | TC-023216 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm) | decision_table | 0 | 1: 1 (FLAG) | blocked_verification |
| BR87_TS1_TC13 | TC-023217 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | blocked_verification |
| BR87_TS1_TC14 | TC-023218 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | blocked_verification |
| BR87_TS1_TC15 | TC-023219 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (FLAG) | blocked_verification |
| BR87_TS1_TC16 | TC-023220 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | blocked_verification |
| BR87_TS1_TC17 | TC-023221 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | blocked_verification |
| BR87_TS1_TC18 | TC-023222 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | blocked_verification |
| BR87_TS1_TC19 | TC-023223 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | blocked_verification |
| BR87_TS1_TC20 | TC-023224 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | blocked_verification |
| BR87_TS1_TC21 | TC-023225 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | blocked_verification |
| BR87_TS1_TC22 | TC-023226 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | blocked_verification |
| BR87_TS1_TC23 | TC-023227 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | blocked_verification |
| BR87_TS1_TC24 | TC-023230 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | blocked_verification |
| BR87_TS1_TC25 | TC-023232 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | blocked_verification |
| BR87_TS1_TC26 | TC-023233 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME | happy_path | 6 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS1_TC27 | TC-023234 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME | happy_path | B | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS1_TC28 | TC-023235 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME | happy_path | A | 1: not stated by the spec (FLAG) | blocked_verification |

### BR87_TS2 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR87_TS2_TC1 | TC-023236 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS2_TC2 | TC-023238 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS2_TC3 | TC-023239 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS2_TC4 | TC-023240 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS2_TC5 | TC-023242 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS2_TC6 | TC-023243 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS2_TC7 | TC-023247 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS2_TC8 | TC-023248 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS2_TC9 | TC-023249 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS2_TC10 | TC-023250 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS2_TC11 | TC-023251 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS2_TC12 | TC-023252 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS2_TC13 | TC-023253 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS2_TC14 | TC-023254 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS2_TC15 | TC-023255 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS2_TC16 | TC-023256 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS2_TC17 | TC-023257 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS2_TC18 | TC-023258 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS2_TC19 | TC-023259 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS2_TC20 | TC-023260 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS2_TC21 | TC-023262 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS2_TC22 | TC-023263 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS2_TC23 | TC-023265 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | blocked_verification |

### BR87_TS3 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR87_TS3_TC1 | TC-023266 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS3_TC2 | TC-023268 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS3_TC3 | TC-023269 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS3_TC4 | TC-023270 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS3_TC5 | TC-023272 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS3_TC6 | TC-023273 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS3_TC7 | TC-023277 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS3_TC8 | TC-023278 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS3_TC9 | TC-023279 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS3_TC10 | TC-023280 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS3_TC11 | TC-023281 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS3_TC12 | TC-023282 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS3_TC13 | TC-023283 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS3_TC14 | TC-023284 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS3_TC15 | TC-023285 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS3_TC16 | TC-023286 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS3_TC17 | TC-023287 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS3_TC18 | TC-023288 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS3_TC19 | TC-023289 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS3_TC20 | TC-023290 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS3_TC21 | TC-023291 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS3_TC22 | TC-023293 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS3_TC23 | TC-023294 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS3_TC24 | TC-023296 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | blocked_verification |

### BR87_TS4 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR87_TS4_TC1 | TC-023297 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS4_TC2 | TC-023299 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS4_TC3 | TC-023300 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS4_TC4 | TC-023301 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS4_TC5 | TC-023303 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS4_TC6 | TC-023304 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS4_TC7 | TC-023308 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS4_TC8 | TC-023309 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS4_TC9 | TC-023310 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS4_TC10 | TC-023311 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS4_TC11 | TC-023312 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS4_TC12 | TC-023313 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS4_TC13 | TC-023314 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS4_TC14 | TC-023315 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS4_TC15 | TC-023316 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS4_TC16 | TC-023317 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS4_TC17 | TC-023318 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS4_TC18 | TC-023319 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS4_TC19 | TC-023320 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS4_TC20 | TC-023321 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS4_TC21 | TC-023323 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS4_TC22 | TC-023324 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS4_TC23 | TC-023326 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | blocked_verification |

### BR87_TS5 BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR87_TS5_TC1 | TC-023327 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only → approved | happy_path | 3 | 1: 2 (ASSERT) | blocked_verification |
| BR87_TS5_TC2 | TC-023328 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | blocked_verification |
| BR87_TS5_TC3 | TC-023329 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | blocked_verification |
| BR87_TS5_TC4 | TC-023330 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | blocked_verification |
| BR87_TS5_TC5 | TC-023331 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | blocked_verification |
| BR87_TS5_TC6 | TC-023332 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | blocked_verification |
| BR87_TS5_TC7 | TC-023333 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | blocked_verification |
| BR87_TS5_TC8 | TC-023334 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | blocked_verification |
| BR87_TS5_TC9 | TC-023335 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | blocked_verification |
| BR87_TS5_TC10 | TC-023336 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | blocked_verification |
| BR87_TS5_TC11 | TC-023337 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | blocked_verification |
| BR87_TS5_TC12 | TC-023338 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | blocked_verification |
| BR87_TS5_TC13 | TC-023339 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | blocked_verification |

### BR87_TS6 BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR87_TS6_TC1 | TC-023341 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS6_TC2 | TC-023342 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS6_TC3 | TC-023343 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS6_TC4 | TC-023344 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS6_TC5 | TC-023345 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS6_TC6 | TC-023346 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS6_TC7 | TC-023347 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS6_TC8 | TC-023348 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS6_TC9 | TC-023349 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 3 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS6_TC10 | TC-023350 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> S -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS6_TC11 | TC-023351 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS6_TC12 | TC-023352 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS6_TC13 | TC-023353 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS6_TC14 | TC-023354 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | blocked_verification |

### BR87_TS7 BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR87_TS7_TC1 | TC-023355 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS7_TC2 | TC-023356 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS7_TC3 | TC-023357 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS7_TC4 | TC-023358 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS7_TC5 | TC-023359 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS7_TC6 | TC-023360 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS7_TC7 | TC-023361 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS7_TC8 | TC-023362 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS7_TC9 | TC-023363 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 3 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS7_TC10 | TC-023364 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> S -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS7_TC11 | TC-023365 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS7_TC12 | TC-023366 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS7_TC13 | TC-023367 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS7_TC14 | TC-023368 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | blocked_verification |

### BR87_TS8 BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR87_TS8_TC1 | TC-023369 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS8_TC2 | TC-023370 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS8_TC3 | TC-023371 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS8_TC4 | TC-023372 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS8_TC5 | TC-023373 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS8_TC6 | TC-023374 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS8_TC7 | TC-023375 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS8_TC8 | TC-023376 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS8_TC9 | TC-023377 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 3 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS8_TC10 | TC-023378 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> S -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS8_TC11 | TC-023379 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS8_TC12 | TC-023380 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS8_TC13 | TC-023381 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS8_TC14 | TC-023382 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | blocked_verification |

### BR87_TS9 BUYPASS ATL105 ACS WIC EBT Merchandise Return – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR87_TS9_TC1 | TC-023383 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | blocked_verification |
| BR87_TS9_TC2 | TC-023384 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | blocked_verification |
| BR87_TS9_TC3 | TC-023385 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | blocked_verification |
| BR87_TS9_TC4 | TC-023386 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | blocked_verification |

### BR87_TS10 BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR87_TS10_TC1 | TC-023388 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS10_TC2 | TC-023389 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm) | valid_flow | 7 -> U | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS10_TC3 | TC-023390 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> U -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS10_TC4 | TC-023391 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS10_TC5 | TC-023392 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | blocked_verification |

### BR87_TS11 BUYPASS ATL105 ACS WIC EBT Merchandise Return – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR87_TS11_TC1 | TC-023393 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS11_TC2 | TC-023394 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm) | valid_flow | 7 -> U | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS11_TC3 | TC-023395 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> U -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS11_TC4 | TC-023396 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS11_TC5 | TC-023397 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | blocked_verification |

### BR87_TS12 BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR87_TS12_TC1 | TC-023398 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS12_TC2 | TC-023399 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm) | valid_flow | 7 -> U | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS12_TC3 | TC-023400 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> U -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS12_TC4 | TC-023401 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS12_TC5 | TC-023402 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | blocked_verification |

### BR87_TS13 BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR87_TS13_TC1 | TC-023403 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | blocked_verification |
| BR87_TS13_TC2 | TC-023404 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | blocked_verification |

### BR87_TS14 BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR87_TS14_TC1 | TC-023406 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS14_TC2 | TC-023407 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS14_TC3 | TC-023408 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (to confirm) (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | blocked_verification |

### BR87_TS15 BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR87_TS15_TC1 | TC-023409 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS15_TC2 | TC-023410 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS15_TC3 | TC-023411 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (to confirm) (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | blocked_verification |

### BR87_TS16 BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR87_TS16_TC1 | TC-023412 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS16_TC2 | TC-023413 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | blocked_verification |
| BR87_TS16_TC3 | TC-023414 | BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (to confirm) (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | blocked_verification |

## Scenarios without test cases

- BR87_TS17 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe
- BR87_TS18 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe
- BR87_TS19 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed
- BR87_TS20 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device
- BR87_TS21 BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe
- BR87_TS22 BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe
- BR87_TS23 BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed
- BR87_TS24 BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device
- BR87_TS25 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe
- BR87_TS26 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe
- BR87_TS27 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed
- BR87_TS28 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device
- BR87_TS29 BUYPASS ATL105 ACS WIC EBT Merchandise Return – Magnetic Stripe
- BR87_TS30 BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Magnetic Stripe
- BR87_TS31 BUYPASS ATL105 ACS WIC EBT Merchandise Return – Manual / Keyed
- BR87_TS32 BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Mobile Commerce Device
- BR87_TS33 BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Magnetic Stripe
- BR87_TS34 BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Magnetic Stripe
- BR87_TS35 BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Manual / Keyed
- BR87_TS36 BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Mobile Commerce Device
- BR87_TS37 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe
- BR87_TS38 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe
- BR87_TS39 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed
- BR87_TS40 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device
- BR87_TS41 BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe
- BR87_TS42 BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe
- BR87_TS43 BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed
- BR87_TS44 BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device
- BR87_TS45 BUYPASS ATL105 ACS WIC EBT Merchandise Return – Magnetic Stripe
- BR87_TS46 BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Magnetic Stripe
- BR87_TS47 BUYPASS ATL105 ACS WIC EBT Merchandise Return – Manual / Keyed
- BR87_TS48 BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Mobile Commerce Device
- BR87_TS49 BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Magnetic Stripe
- BR87_TS50 BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Magnetic Stripe
- BR87_TS51 BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Manual / Keyed
- BR87_TS52 BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Mobile Commerce Device
- BR87_TS53 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe
- BR87_TS54 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe
- BR87_TS55 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed
- BR87_TS56 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device
- BR87_TS57 BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe
- BR87_TS58 BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe
- BR87_TS59 BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed
- BR87_TS60 BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device
- BR87_TS61 BUYPASS ATL105 ACS WIC EBT Merchandise Return – Magnetic Stripe
- BR87_TS62 BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Magnetic Stripe
- BR87_TS63 BUYPASS ATL105 ACS WIC EBT Merchandise Return – Manual / Keyed
- BR87_TS64 BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Mobile Commerce Device
- BR87_TS65 BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Magnetic Stripe
- BR87_TS66 BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Magnetic Stripe
- BR87_TS67 BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Manual / Keyed
- BR87_TS68 BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Mobile Commerce Device
- BR87_TS69 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe
- BR87_TS70 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe
- BR87_TS71 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed
- BR87_TS72 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device
- BR87_TS73 BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe
- BR87_TS74 BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe
- BR87_TS75 BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed
- BR87_TS76 BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device
- BR87_TS77 BUYPASS ATL105 ACS WIC EBT Merchandise Return – Magnetic Stripe
- BR87_TS78 BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Magnetic Stripe
- BR87_TS79 BUYPASS ATL105 ACS WIC EBT Merchandise Return – Manual / Keyed
- BR87_TS80 BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Mobile Commerce Device
- BR87_TS81 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe
- BR87_TS82 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe
- BR87_TS83 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed
- BR87_TS84 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device
- BR87_TS85 BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe
- BR87_TS86 BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe
- BR87_TS87 BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed
- BR87_TS88 BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device
- BR87_TS89 BUYPASS ATL105 ACS WIC EBT Merchandise Return – Magnetic Stripe
- BR87_TS90 BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Magnetic Stripe
- BR87_TS91 BUYPASS ATL105 ACS WIC EBT Merchandise Return – Manual / Keyed
- BR87_TS92 BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Mobile Commerce Device
- BR87_TS93 BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Magnetic Stripe
- BR87_TS94 BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Magnetic Stripe
- BR87_TS95 BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Manual / Keyed
- BR87_TS96 BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Mobile Commerce Device
- BR87_TS97 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe
- BR87_TS98 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe
- BR87_TS99 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed
- BR87_TS100 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device
- BR87_TS101 BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe
- BR87_TS102 BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe
- BR87_TS103 BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed
- BR87_TS104 BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device
- BR87_TS105 BUYPASS ATL105 ACS WIC EBT Merchandise Return – Magnetic Stripe
- BR87_TS106 BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Magnetic Stripe
- BR87_TS107 BUYPASS ATL105 ACS WIC EBT Merchandise Return – Manual / Keyed
- BR87_TS108 BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Mobile Commerce Device
- BR87_TS109 BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Magnetic Stripe
- BR87_TS110 BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Magnetic Stripe
- BR87_TS111 BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Manual / Keyed
- BR87_TS112 BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Mobile Commerce Device

## Planned but not generated

- BR87_TS1 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR87_TS1 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR87_TS1 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS1 : TEMPLATE_NOT_FOR_SCENARIO: 42 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS2 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR87_TS2 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR87_TS2 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS2 : TEMPLATE_NOT_FOR_SCENARIO: 48 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS3 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR87_TS3 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR87_TS3 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS3 : TEMPLATE_NOT_FOR_SCENARIO: 48 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS4 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR87_TS4 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR87_TS4 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS4 : TEMPLATE_NOT_FOR_SCENARIO: 49 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS5 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS5 : TEMPLATE_NOT_FOR_SCENARIO: 103 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS6 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS6 : TEMPLATE_NOT_FOR_SCENARIO: 103 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS7 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS7 : TEMPLATE_NOT_FOR_SCENARIO: 103 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS8 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS8 : TEMPLATE_NOT_FOR_SCENARIO: 103 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS9 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR87_TS9 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR87_TS9 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS9 : TEMPLATE_NOT_FOR_SCENARIO: 111 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS10 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR87_TS10 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR87_TS10 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS10 : TEMPLATE_NOT_FOR_SCENARIO: 111 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS11 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR87_TS11 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR87_TS11 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS11 : TEMPLATE_NOT_FOR_SCENARIO: 111 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS12 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR87_TS12 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR87_TS12 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS12 : TEMPLATE_NOT_FOR_SCENARIO: 111 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS13 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR87_TS13 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR87_TS13 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS13 : TEMPLATE_NOT_FOR_SCENARIO: 114 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS14 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR87_TS14 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR87_TS14 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS14 : TEMPLATE_NOT_FOR_SCENARIO: 114 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS15 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR87_TS15 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR87_TS15 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS15 : TEMPLATE_NOT_FOR_SCENARIO: 114 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS16 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR87_TS16 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR87_TS16 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS16 : TEMPLATE_NOT_FOR_SCENARIO: 114 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS17 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR87_TS17 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR87_TS17 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS17 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS18 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR87_TS18 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR87_TS18 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS18 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS19 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR87_TS19 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR87_TS19 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS19 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS20 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR87_TS20 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR87_TS20 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS20 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS21 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR87_TS21 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR87_TS21 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS21 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS22 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR87_TS22 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR87_TS22 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS22 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS23 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR87_TS23 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR87_TS23 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS23 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS24 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR87_TS24 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR87_TS24 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS24 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS25 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR87_TS25 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR87_TS25 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS25 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS26 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR87_TS26 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR87_TS26 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS26 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS27 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR87_TS27 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR87_TS27 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS27 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS28 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR87_TS28 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR87_TS28 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS28 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS29 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR87_TS29 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR87_TS29 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS29 : TEMPLATE_NOT_FOR_SCENARIO: 8 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS30 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR87_TS30 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR87_TS30 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS30 : TEMPLATE_NOT_FOR_SCENARIO: 8 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS31 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR87_TS31 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR87_TS31 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS31 : TEMPLATE_NOT_FOR_SCENARIO: 8 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS32 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR87_TS32 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR87_TS32 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS32 : TEMPLATE_NOT_FOR_SCENARIO: 8 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS33 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR87_TS33 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR87_TS33 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS33 : TEMPLATE_NOT_FOR_SCENARIO: 8 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS34 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR87_TS34 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR87_TS34 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS34 : TEMPLATE_NOT_FOR_SCENARIO: 8 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS35 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR87_TS35 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR87_TS35 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS35 : TEMPLATE_NOT_FOR_SCENARIO: 8 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS36 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR87_TS36 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR87_TS36 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS36 : TEMPLATE_NOT_FOR_SCENARIO: 8 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS69 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR87_TS69 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR87_TS69 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS69 : TEMPLATE_NOT_FOR_SCENARIO: 6 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS70 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR87_TS70 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR87_TS70 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS70 : TEMPLATE_NOT_FOR_SCENARIO: 6 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS71 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR87_TS71 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR87_TS71 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS71 : TEMPLATE_NOT_FOR_SCENARIO: 6 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS72 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR87_TS72 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR87_TS72 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS72 : TEMPLATE_NOT_FOR_SCENARIO: 6 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS73 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR87_TS73 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR87_TS73 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS73 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS74 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR87_TS74 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR87_TS74 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS74 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS75 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR87_TS75 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR87_TS75 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS75 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS76 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR87_TS76 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR87_TS76 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS76 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS77 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR87_TS77 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR87_TS77 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS77 : TEMPLATE_NOT_FOR_SCENARIO: 12 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS78 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR87_TS78 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR87_TS78 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS78 : TEMPLATE_NOT_FOR_SCENARIO: 12 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS79 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR87_TS79 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR87_TS79 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS79 : TEMPLATE_NOT_FOR_SCENARIO: 12 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS80 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR87_TS80 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR87_TS80 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR87_TS80 : TEMPLATE_NOT_FOR_SCENARIO: 12 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR87_TS37 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS38 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS39 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS40 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS41 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS42 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS43 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS44 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS45 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS46 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS47 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS48 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS49 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS50 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS51 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS52 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS53 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS54 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS55 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS56 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS57 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS58 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS59 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS60 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS61 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS62 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS63 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS64 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS65 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS66 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS67 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS68 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS81 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS82 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS83 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS84 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS85 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS86 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS87 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS88 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS89 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS90 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS91 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS92 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS93 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS94 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS95 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS96 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS97 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS98 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS99 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS100 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS101 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS102 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS103 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS104 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS105 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS106 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS107 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS108 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS109 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS110 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS111 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR87_TS112 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)

## Follow-on legs (reversal / void / cancellation ...)

16 of 16 follow-on leg combination(s) run inside a flow test case; 0 not exercised, 0 blocked.

## Coverage gaps (32)

| Kind | Scenario / leg / template | Reason |
|---|---|---|
| scenario_without_test_cases | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-EBT-ACS_WIC-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-EBT-ACS_WIC-RETURN-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-EBT-ACS_WIC-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-EBT-ACS_WIC-RETURN-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |

## Validation findings

- T3_entry_lifecycle: TC-023217 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-023218 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-023219 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-023220 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-023222 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-023222 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-023223 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-023224 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-023224 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-023224 step 4: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-023225 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-023226 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-023329 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-023330 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-023331 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-023331 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-023332 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-023332 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-023333 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-023334 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-023335 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-023335 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-023336 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-023337 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-023339 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-023384 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-023385 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
