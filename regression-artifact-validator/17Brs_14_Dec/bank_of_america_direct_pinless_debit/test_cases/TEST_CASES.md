# Test cases - BR9 BUYPASS ATL105 Bank of America Direct PINless POS Debit

Build `pinless-cardtype-fix-3dd3c49680`; mapping status **candidate**; merchants: **placeholder**; catalog `config/transaction_patterns.json` generated-2026-11-13.3.

Transaction-level test cases: each is a business transaction or flow run end to end. The spec's data-element rules are checked inside every step (rule checks); device rules are checkpoints. The test data is the request of each step; the expected response is on the test case, per step.

Naming: BR = `{Platform} {Spec} {Network} {Program}`; scenario = `{BR} {Transaction Category} – {Entry Mode}`; test case = `{BR} {Merchant} {Transaction Category} – {Entry Mode} {flow} → {outcome}`.

## Summary

| Measure | Value |
|---|---|
| Scenarios | 30 |
| Test cases | 50 |
| By status | pending_sme: 50 |
| By polarity | Positive: 42, Negative: 8 |
| Verification | PASS: 50 |
| Verification level | PASS: 46, PASS_WITH_ADVISORIES: 4 (PASS_WITH_ADVISORIES = no rule violated, but some constraints are not verifiable by the producer) |
| Response code tiers | FLAG: 31, ASSERT: 17, INFER: 2 |
| Scenarios with test cases | 4 / 30 |
| Validation | 9 finding(s) |

## By type

| Type | Test cases |
|---|---|
| happy_path Happy path | 20 |
| decision_table Decision table | 3 |
| valid_flow Valid flow | 6 |
| fault_recovery Fault / recovery | 4 |
| idempotency_retry Idempotency / duplicate / retry | 2 |
| running_total Running total / state | 4 |
| response_check Response / oracle check | 6 |
| single_rule_broken Single rule broken | 5 |

## BR9 BUYPASS ATL105 Bank of America Direct PINless POS Debit


### BR9_TS1 BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR9_TS1_TC1 | TC-052309 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture Required field Terminal Identifier omitted → declined | single_rule_broken | Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR9_TS1_TC2 | TC-052310 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture Required field Terminal Identifier sent empty → declined | single_rule_broken | Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR9_TS1_TC3 | TC-052249 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR9_TS1_TC4 | TC-052250 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR9_TS1_TC5 | TC-052251 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR9_TS1_TC6 | TC-052252 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR9_TS1_TC7 | TC-052253 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR9_TS1_TC8 | TC-052255 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR9_TS1_TC9 | TC-052256 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR9_TS1_TC10 | TC-052260 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR9_TS1_TC11 | TC-052261 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR9_TS1_TC12 | TC-052262 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm) | decision_table | 0 | 1: 1 (FLAG) | pending_sme |
| BR9_TS1_TC13 | TC-052263 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] | valid_flow | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR9_TS1_TC14 | TC-052264 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR9_TS1_TC15 | TC-052265 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR9_TS1_TC16 | TC-052266 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR9_TS1_TC17 | TC-052267 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR9_TS1_TC18 | TC-052268 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: no response expected ; 2: no response expected ; 3: no response expected ; 4: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR9_TS1_TC19 | TC-052269 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR9_TS1_TC20 | TC-052272 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR9_TS1_TC21 | TC-052273 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR9_TS1_TC22 | TC-052274 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME | happy_path | 6 | 1: not stated by the spec (FLAG) | pending_sme |
| BR9_TS1_TC23 | TC-052275 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR9_TS1_TC24 | TC-052276 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME | happy_path | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR9_TS1_TC25 | TC-052277 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR9_TS1_TC26 | TC-052278 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR9_TS2 BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR9_TS2_TC1 | TC-052311 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture Terminal Identifier one byte over its documented maximum length (22) → declined (support to confirm) | single_rule_broken | Financial Transaction Request | not stated by the spec (FLAG) | pending_sme |
| BR9_TS2_TC2 | TC-052279 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR9_TS2_TC3 | TC-052281 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR9_TS2_TC4 | TC-052282 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR9_TS2_TC5 | TC-052283 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR9_TS2_TC6 | TC-052285 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR9_TS2_TC7 | TC-052286 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR9_TS2_TC8 | TC-052290 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] (support to confirm) | valid_flow | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR9_TS2_TC9 | TC-052291 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR9_TS2_TC10 | TC-052292 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR9_TS2_TC11 | TC-052293 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR9_TS2_TC12 | TC-052294 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR9_TS2_TC13 | TC-052295 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: no response expected ; 2: no response expected ; 3: no response expected ; 4: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR9_TS2_TC14 | TC-052296 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR9_TS2_TC15 | TC-052298 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR9_TS2_TC16 | TC-052299 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR9_TS2_TC17 | TC-052300 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR9_TS3 BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR9_TS3_TC1 | TC-052308 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined | single_rule_broken | Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR9_TS3_TC2 | TC-052301 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR9_TS3_TC3 | TC-052302 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR9_TS3_TC4 | TC-052304 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm) | single_rule_broken | 7 -> U | 1: 0 (ASSERT) ; 2: 1 (FLAG) | pending_sme |

### BR9_TS4 BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR9_TS4_TC1 | TC-052305 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR9_TS4_TC2 | TC-052306 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR9_TS4_TC3 | TC-052307 | BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

## Scenarios without test cases

- BR9_TS5 BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR9_TS6 BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR9_TS7 BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR9_TS8 BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR9_TS9 BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Magnetic Stripe
- BR9_TS10 BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe
- BR9_TS11 BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR9_TS12 BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR9_TS13 BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Magnetic Stripe
- BR9_TS14 BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe
- BR9_TS15 BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR9_TS16 BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR9_TS17 BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Magnetic Stripe
- BR9_TS18 BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe
- BR9_TS19 BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR9_TS20 BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR9_TS21 BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Magnetic Stripe
- BR9_TS22 BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe
- BR9_TS23 BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR9_TS24 BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR9_TS25 BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Magnetic Stripe
- BR9_TS26 BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe
- BR9_TS27 BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR9_TS28 BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR9_TS29 BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Magnetic Stripe
- BR9_TS30 BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe

## Planned but not generated

- BR9_TS1 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR9_TS1 G-HP-3ae9d52bbf: leg 1 is a REVERSAL follow-on with no original leg in the same flow: a follow-on is only sent after its original (Sequence Number persists from the initial request, p.409)
- BR9_TS1 G-HP-6869eab52b: leg 1 is a CANCELLATION follow-on with no original leg in the same flow: a follow-on is only sent after its original (Sequence Number persists from the initial request, p.409)
- BR9_TS1 G-HP-694f4509b7: TRANSACTION_IDENTITY_AWAITING: ELECTRONIC_VOUCHER transaction code is only stated for {'network': ['NEVADA', 'KENTUCKY', 'ACS_WIC']} (p.120: '0086 eWIC Voucher Clear'); confirm this subject's code with the SME
- BR9_TS1 : TEMPLATE_NOT_FOR_SCENARIO: 13 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR9_TS2 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR9_TS2 : TEMPLATE_NOT_FOR_SCENARIO: 26 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR9_TS3 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR9_TS3 : TEMPLATE_NOT_FOR_SCENARIO: 72 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR9_TS4 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR9_TS4 : TEMPLATE_NOT_FOR_SCENARIO: 73 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR9_TS5 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR9_TS5 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR9_TS6 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR9_TS6 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR9_TS7 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR9_TS7 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR9_TS8 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR9_TS8 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR9_TS9 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR9_TS9 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR9_TS10 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR9_TS10 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR9_TS19 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR9_TS19 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR9_TS20 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR9_TS20 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR9_TS21 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR9_TS21 : TEMPLATE_NOT_FOR_SCENARIO: 7 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR9_TS22 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR9_TS22 : TEMPLATE_NOT_FOR_SCENARIO: 7 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR9_TS11 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR9_TS12 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR9_TS13 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR9_TS14 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR9_TS15 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR9_TS16 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR9_TS17 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR9_TS18 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR9_TS23 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR9_TS24 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR9_TS25 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR9_TS26 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR9_TS27 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR9_TS28 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR9_TS29 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR9_TS30 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)

## Follow-on legs (reversal / void / cancellation ...)

2 of 2 follow-on leg combination(s) run inside a flow test case; 0 not exercised, 0 blocked.

## Coverage gaps (10)

| Kind | Scenario / leg / template | Reason |
|---|---|---|
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |

## Validation findings

- T3_entry_lifecycle: TC-052263 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-052264 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-052266 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-052266 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-052267 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-052268 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-052268 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-052268 step 4: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-052304 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
