# Traceability - requirement -> scenario -> test case -> test data

Each business requirement (BR) lists its scenarios; each scenario its test cases; each test case one row per leg with that leg's own test data file. Scenarios of contexts awaiting SME are listed with no test cases. Reverse indexes at the end.

## Summary

| Measure | Count |
|---|---:|
| business requirements | 3 |
| scenarios | 248 |
| test cases | 1857 |
| blocked without test data | 1 |
| legs | 1472 |
| leg files | 1472 |
| missing files | 0 |
| awaiting sme | 96 |
| orphan scenarios | 15 |
| no request by design | 171 |
| brs without scenarios | 0 |

Gate: every BR has >= 1 scenario; every scenario has test cases or is awaiting SME; every leg has a file that exists. Result: **FAIL**

## BUYPASS ATL105 MasterCard Credit (`BR-12B94100`)

Supporting citations: p.511; p.81; p.81; p.81; p.83; p.83; p.83; p.83; p.83; p.83; p.86; p.86; p.86; p.161; p.161; p.161; p.161; p.161; p.162; p.162

### SC-ATL105-6ADB5621 - BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback @ General Retail · attended POS
- Status: valid; context status: general; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009322 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only → approv | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009322.json](test_data/TD-TC-009322.json) |
| TC-009323 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only with Fut | Happy path | Positive | needs_client_input | BR-628-2 p.628; p.511; p.83 | 1 | Authorization Only | [TD-TC-009323.json](test_data/TD-TC-009323.json) |
| TC-009324 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Ca | Single rule broken | Negative | needs_client_input | p.546; p.368; BR-85-10 p.85 | 1 | Authorization Only | [TD-TC-009324.step1.auth-only.json](test_data/TD-TC-009324.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009324.step2.cancellation.json](test_data/TD-TC-009324.step2.cancellation.json) |
| TC-009325 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Ca | Single rule broken | Negative | needs_client_input | p.546; p.368; p.511 | 1 | Authorization Only | [TD-TC-009325.step1.auth-only.json](test_data/TD-TC-009325.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009325.step2.cancellation.json](test_data/TD-TC-009325.step2.cancellation.json) |
| TC-009326 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Pu | Single rule broken | Negative | needs_client_input | p.545; BR-409-1 p.409; BR-409-2 p.409 | 1 | Authorization Only | [TD-TC-009326.step1.auth-only.json](test_data/TD-TC-009326.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009326.step2.completion.json](test_data/TD-TC-009326.step2.completion.json) |
| TC-009327 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Pu | Single rule broken | Negative | needs_client_input | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009327.step1.auth-only.json](test_data/TD-TC-009327.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009327.step2.completion.json](test_data/TD-TC-009327.step2.completion.json) |
| TC-009328 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Ca | Valid flow | Positive | needs_client_input | p.546; p.368; BR-85-10 p.85 | 1 | Authorization Only | [TD-TC-009328.step1.auth-only.json](test_data/TD-TC-009328.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009328.step2.cancellation.json](test_data/TD-TC-009328.step2.cancellation.json) |
| TC-009329 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Pu | Valid flow | Positive | needs_client_input | p.545; BR-409-1 p.409; BR-368-2 p.368 | 1 | Authorization Only | [TD-TC-009329.step1.auth-only.json](test_data/TD-TC-009329.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009329.step2.completion.json](test_data/TD-TC-009329.step2.completion.json) |
| TC-009330 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Pu | Valid flow | Positive | needs_client_input | p.545; p.545; p.546 | 1 | Authorization Only | [TD-TC-009330.step1.auth-only.json](test_data/TD-TC-009330.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009330.step2.completion.json](test_data/TD-TC-009330.step2.completion.json) |
|  |  |  |  |  | 3 | Purchase Reversal | [TD-TC-009330.step3.reversal.json](test_data/TD-TC-009330.step3.reversal.json) |
| TC-009331 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Pu | Valid flow | Positive | needs_client_input | p.545; p.545; p.39 | 1 | Authorization Only | [TD-TC-009331.step1.auth-only.json](test_data/TD-TC-009331.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009331.step2.completion.json](test_data/TD-TC-009331.step2.completion.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009331.step3.timeout-reversal.json](test_data/TD-TC-009331.step3.timeout-reversal.json) |
| TC-009332 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Pu | Valid flow | Positive | needs_client_input | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009332.step1.auth-only.json](test_data/TD-TC-009332.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009332.step2.completion.json](test_data/TD-TC-009332.step2.completion.json) |
| TC-009333 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Pu | Valid flow | Positive | needs_client_input | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009333.step1.auth-only.json](test_data/TD-TC-009333.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009333.step2.completion.json](test_data/TD-TC-009333.step2.completion.json) |
| TC-009334 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Ca | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Authorization Only | [TD-TC-009334.step1.auth-only.json](test_data/TD-TC-009334.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009334.step2.cancellation.json](test_data/TD-TC-009334.step2.cancellation.json) |
| TC-009335 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Au | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Authorization Only | [TD-TC-009335.step1.auth-only.json](test_data/TD-TC-009335.step1.auth-only.json) |
|  |  |  |  |  | 2 | Authorization Only | [TD-TC-009335.step2.split-tender.json](test_data/TD-TC-009335.step2.split-tender.json) |
| TC-009336 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Ca | Invalid state transition | Negative | needs_client_input | p.546; p.511; p.83 | 1 | Authorization Only | [TD-TC-009336.step1.auth-only.json](test_data/TD-TC-009336.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009336.step2.cancellation.json](test_data/TD-TC-009336.step2.cancellation.json) |
|  |  |  |  |  | 3 | Cancellation | [TD-TC-009336.step3.cancellation.json](test_data/TD-TC-009336.step3.cancellation.json) |
| TC-009337 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Ca | Time-based | Positive | requires_review | BR-85-2 p.85; p.511; p.83 | 1 | Authorization Only | [TD-TC-009337.step1.auth-only.json](test_data/TD-TC-009337.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009337.step2.cancellation.json](test_data/TD-TC-009337.step2.cancellation.json) |
| TC-009338 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Ca | Running total / state | Positive | requires_review | p.546; p.368; BR-181-1 p.181 | 1 | Authorization Only | [TD-TC-009338.step1.auth-only.json](test_data/TD-TC-009338.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009338.step2.cancellation.json](test_data/TD-TC-009338.step2.cancellation.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009338.step3.totals.json](test_data/TD-TC-009338.step3.totals.json) |
| TC-009339 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Pu | Running total / state | Positive | requires_review | p.545; BR-181-1 p.181; BR-183-1 p.183 | 1 | Authorization Only | [TD-TC-009339.step1.auth-only.json](test_data/TD-TC-009339.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009339.step2.completion.json](test_data/TD-TC-009339.step2.completion.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009339.step3.totals.json](test_data/TD-TC-009339.step3.totals.json) |
| TC-009340 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then To | Running total / state | Positive | requires_review | p.545; BR-181-1 p.181; BR-183-1 p.183 | 1 | Authorization Only | [TD-TC-009340.step1.auth-only.json](test_data/TD-TC-009340.step1.auth-only.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-009340.step2.totals.json](test_data/TD-TC-009340.step2.totals.json) |
| TC-009341 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Pu | Response / oracle check | Negative | needs_client_input | p.545; BR-409-1 p.409; BR-368-2 p.368 | 1 | Authorization Only | [TD-TC-009341.step1.auth-only.json](test_data/TD-TC-009341.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009341.step2.completion.json](test_data/TD-TC-009341.step2.completion.json) |
| TC-009342 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only (card is | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009342.json](test_data/TD-TC-009342.json) |

### SC-ATL105-D5FF2646 - BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback @ Hospitality · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009546 BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Chip Fallback Authorization Only → | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009546.json](test_data/TD-TC-009546.json) |
| TC-009547 BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Chip Fallback Authorization Only ( | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009547.json](test_data/TD-TC-009547.json) |

### SC-ATL105-FDF8FDF0 - BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback @ Petroleum · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009583 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Chip Fallback Authorization Only → a | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009583.json](test_data/TD-TC-009583.json) |
| TC-009584 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Chip Fallback Authorization Only (ca | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009584.json](test_data/TD-TC-009584.json) |

### SC-ATL105-16B42CC8 - BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback @ Supermarket · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-A91378A8 - BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback @ Utilities · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-CE3AE8B8 - BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe @ General Retail · attended POS
- Status: valid; context status: general; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009280 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009280.json](test_data/TD-TC-009280.json) |
| TC-009281 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization | Happy path | Positive | needs_client_input | BR-628-2 p.628; p.511; p.83 | 1 | Authorization Only | [TD-TC-009281.json](test_data/TD-TC-009281.json) |
| TC-009282 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization | Single rule broken | Negative | needs_client_input | p.546; p.368; BR-85-10 p.85 | 1 | Authorization Only | [TD-TC-009282.step1.auth-only.json](test_data/TD-TC-009282.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009282.step2.cancellation.json](test_data/TD-TC-009282.step2.cancellation.json) |
| TC-009283 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization | Single rule broken | Negative | needs_client_input | p.546; p.368; p.511 | 1 | Authorization Only | [TD-TC-009283.step1.auth-only.json](test_data/TD-TC-009283.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009283.step2.cancellation.json](test_data/TD-TC-009283.step2.cancellation.json) |
| TC-009284 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization | Single rule broken | Negative | needs_client_input | p.545; BR-409-1 p.409; BR-409-2 p.409 | 1 | Authorization Only | [TD-TC-009284.step1.auth-only.json](test_data/TD-TC-009284.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009284.step2.completion.json](test_data/TD-TC-009284.step2.completion.json) |
| TC-009285 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization | Single rule broken | Negative | needs_client_input | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009285.step1.auth-only.json](test_data/TD-TC-009285.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009285.step2.completion.json](test_data/TD-TC-009285.step2.completion.json) |
| TC-009286 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization | Valid flow | Positive | needs_client_input | p.546; p.368; BR-85-10 p.85 | 1 | Authorization Only | [TD-TC-009286.step1.auth-only.json](test_data/TD-TC-009286.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009286.step2.cancellation.json](test_data/TD-TC-009286.step2.cancellation.json) |
| TC-009287 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization | Valid flow | Positive | needs_client_input | p.545; BR-409-1 p.409; BR-368-2 p.368 | 1 | Authorization Only | [TD-TC-009287.step1.auth-only.json](test_data/TD-TC-009287.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009287.step2.completion.json](test_data/TD-TC-009287.step2.completion.json) |
| TC-009288 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization | Valid flow | Positive | needs_client_input | p.545; p.545; p.546 | 1 | Authorization Only | [TD-TC-009288.step1.auth-only.json](test_data/TD-TC-009288.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009288.step2.completion.json](test_data/TD-TC-009288.step2.completion.json) |
|  |  |  |  |  | 3 | Purchase Reversal | [TD-TC-009288.step3.reversal.json](test_data/TD-TC-009288.step3.reversal.json) |
| TC-009289 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization | Valid flow | Positive | needs_client_input | p.545; p.545; p.39 | 1 | Authorization Only | [TD-TC-009289.step1.auth-only.json](test_data/TD-TC-009289.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009289.step2.completion.json](test_data/TD-TC-009289.step2.completion.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009289.step3.timeout-reversal.json](test_data/TD-TC-009289.step3.timeout-reversal.json) |
| TC-009290 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization | Valid flow | Positive | needs_client_input | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009290.step1.auth-only.json](test_data/TD-TC-009290.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009290.step2.completion.json](test_data/TD-TC-009290.step2.completion.json) |
| TC-009291 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization | Valid flow | Positive | needs_client_input | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009291.step1.auth-only.json](test_data/TD-TC-009291.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009291.step2.completion.json](test_data/TD-TC-009291.step2.completion.json) |
| TC-009292 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Authorization Only | [TD-TC-009292.step1.auth-only.json](test_data/TD-TC-009292.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009292.step2.cancellation.json](test_data/TD-TC-009292.step2.cancellation.json) |
| TC-009293 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Authorization Only | [TD-TC-009293.step1.auth-only.json](test_data/TD-TC-009293.step1.auth-only.json) |
|  |  |  |  |  | 2 | Authorization Only | [TD-TC-009293.step2.split-tender.json](test_data/TD-TC-009293.step2.split-tender.json) |
| TC-009294 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization | Invalid state transition | Negative | needs_client_input | p.546; p.511; p.83 | 1 | Authorization Only | [TD-TC-009294.step1.auth-only.json](test_data/TD-TC-009294.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009294.step2.cancellation.json](test_data/TD-TC-009294.step2.cancellation.json) |
|  |  |  |  |  | 3 | Cancellation | [TD-TC-009294.step3.cancellation.json](test_data/TD-TC-009294.step3.cancellation.json) |
| TC-009295 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization | Time-based | Positive | requires_review | BR-85-2 p.85; p.511; p.83 | 1 | Authorization Only | [TD-TC-009295.step1.auth-only.json](test_data/TD-TC-009295.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009295.step2.cancellation.json](test_data/TD-TC-009295.step2.cancellation.json) |
| TC-009296 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization | Running total / state | Positive | requires_review | p.546; p.368; BR-181-1 p.181 | 1 | Authorization Only | [TD-TC-009296.step1.auth-only.json](test_data/TD-TC-009296.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009296.step2.cancellation.json](test_data/TD-TC-009296.step2.cancellation.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009296.step3.totals.json](test_data/TD-TC-009296.step3.totals.json) |
| TC-009297 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization | Running total / state | Positive | requires_review | p.545; BR-181-1 p.181; BR-183-1 p.183 | 1 | Authorization Only | [TD-TC-009297.step1.auth-only.json](test_data/TD-TC-009297.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009297.step2.completion.json](test_data/TD-TC-009297.step2.completion.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009297.step3.totals.json](test_data/TD-TC-009297.step3.totals.json) |
| TC-009298 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization | Running total / state | Positive | requires_review | p.545; BR-181-1 p.181; BR-183-1 p.183 | 1 | Authorization Only | [TD-TC-009298.step1.auth-only.json](test_data/TD-TC-009298.step1.auth-only.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-009298.step2.totals.json](test_data/TD-TC-009298.step2.totals.json) |
| TC-009299 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization | Response / oracle check | Negative | needs_client_input | p.545; BR-409-1 p.409; BR-368-2 p.368 | 1 | Authorization Only | [TD-TC-009299.step1.auth-only.json](test_data/TD-TC-009299.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009299.step2.completion.json](test_data/TD-TC-009299.step2.completion.json) |
| TC-009300 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009300.json](test_data/TD-TC-009300.json) |

### SC-ATL105-FCBF0C27 - BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe @ General Retail · unattended CAT
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-A4123EFA - BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe @ Hospitality · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009542 BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Contactless Magnetic Stripe Author | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009542.json](test_data/TD-TC-009542.json) |
| TC-009543 BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Contactless Magnetic Stripe Author | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009543.json](test_data/TD-TC-009543.json) |

### SC-ATL105-DB112FC7 - BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe @ Hospitality · unattended CAT
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-95140904 - BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe @ Petroleum · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009579 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Contactless Magnetic Stripe Authoriz | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009579.json](test_data/TD-TC-009579.json) |
| TC-009580 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Contactless Magnetic Stripe Authoriz | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009580.json](test_data/TD-TC-009580.json) |

### SC-ATL105-AB7323EA - BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe @ Petroleum · unattended CAT (fuel machine)
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009659 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authoriz | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009659.json](test_data/TD-TC-009659.json) |
| TC-009660 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authoriz | Valid flow | Positive | needs_client_input | p.546; p.368; BR-85-10 p.85 | 1 | Authorization Only | [TD-TC-009660.step1.auth-only.json](test_data/TD-TC-009660.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009660.step2.cancellation.json](test_data/TD-TC-009660.step2.cancellation.json) |
| TC-009661 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authoriz | Valid flow | Positive | needs_client_input | p.545; BR-409-1 p.409; BR-368-2 p.368 | 1 | Authorization Only | [TD-TC-009661.step1.auth-only.json](test_data/TD-TC-009661.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009661.step2.completion.json](test_data/TD-TC-009661.step2.completion.json) |
| TC-009662 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authoriz | Valid flow | Positive | needs_client_input | p.545; p.545; p.39 | 1 | Authorization Only | [TD-TC-009662.step1.auth-only.json](test_data/TD-TC-009662.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009662.step2.completion.json](test_data/TD-TC-009662.step2.completion.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009662.step3.timeout-reversal.json](test_data/TD-TC-009662.step3.timeout-reversal.json) |
| TC-009663 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authoriz | Valid flow | Positive | needs_client_input | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009663.step1.auth-only.json](test_data/TD-TC-009663.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009663.step2.completion.json](test_data/TD-TC-009663.step2.completion.json) |
| TC-009664 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authoriz | Valid flow | Positive | needs_client_input | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009664.step1.auth-only.json](test_data/TD-TC-009664.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009664.step2.completion.json](test_data/TD-TC-009664.step2.completion.json) |
| TC-009665 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authoriz | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Authorization Only | [TD-TC-009665.step1.auth-only.json](test_data/TD-TC-009665.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009665.step2.cancellation.json](test_data/TD-TC-009665.step2.cancellation.json) |
| TC-009666 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authoriz | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Authorization Only | [TD-TC-009666.step1.auth-only.json](test_data/TD-TC-009666.step1.auth-only.json) |
|  |  |  |  |  | 2 | Authorization Only | [TD-TC-009666.step2.split-tender.json](test_data/TD-TC-009666.step2.split-tender.json) |
| TC-009667 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authoriz | Invalid state transition | Negative | needs_client_input | p.546; p.511; p.83 | 1 | Authorization Only | [TD-TC-009667.step1.auth-only.json](test_data/TD-TC-009667.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009667.step2.cancellation.json](test_data/TD-TC-009667.step2.cancellation.json) |
|  |  |  |  |  | 3 | Cancellation | [TD-TC-009667.step3.cancellation.json](test_data/TD-TC-009667.step3.cancellation.json) |
| TC-009668 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authoriz | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009668.json](test_data/TD-TC-009668.json) |

### SC-ATL105-4A9C161D - BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe @ Supermarket · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-50E5DBD6 - BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe @ Supermarket · unattended CAT
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-52D5AFE1 - BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe @ Utilities · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-D52C068B - BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe @ Utilities · unattended CAT
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-ED496ED8 - BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device @ General Retail · attended POS
- Status: unconfirmed; context status: general; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009364 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Author | Happy path | Positive | pending_sme | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009364.json](test_data/TD-TC-009364.json) |
| TC-009365 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Author | Happy path | Positive | pending_sme | BR-628-2 p.628; p.511; p.83 | 1 | Authorization Only | [TD-TC-009365.json](test_data/TD-TC-009365.json) |
| TC-009366 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Author | Single rule broken | Negative | pending_sme | p.546; p.368; BR-85-10 p.85 | 1 | Authorization Only | [TD-TC-009366.step1.auth-only.json](test_data/TD-TC-009366.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009366.step2.cancellation.json](test_data/TD-TC-009366.step2.cancellation.json) |
| TC-009367 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Author | Single rule broken | Negative | pending_sme | p.546; p.368; p.511 | 1 | Authorization Only | [TD-TC-009367.step1.auth-only.json](test_data/TD-TC-009367.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009367.step2.cancellation.json](test_data/TD-TC-009367.step2.cancellation.json) |
| TC-009368 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Author | Single rule broken | Negative | pending_sme | p.545; BR-409-1 p.409; BR-409-2 p.409 | 1 | Authorization Only | [TD-TC-009368.step1.auth-only.json](test_data/TD-TC-009368.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009368.step2.completion.json](test_data/TD-TC-009368.step2.completion.json) |
| TC-009369 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Author | Single rule broken | Negative | pending_sme | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009369.step1.auth-only.json](test_data/TD-TC-009369.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009369.step2.completion.json](test_data/TD-TC-009369.step2.completion.json) |
| TC-009370 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Author | Valid flow | Positive | pending_sme | p.546; p.368; BR-85-10 p.85 | 1 | Authorization Only | [TD-TC-009370.step1.auth-only.json](test_data/TD-TC-009370.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009370.step2.cancellation.json](test_data/TD-TC-009370.step2.cancellation.json) |
| TC-009371 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Author | Valid flow | Positive | pending_sme | p.545; BR-409-1 p.409; BR-368-2 p.368 | 1 | Authorization Only | [TD-TC-009371.step1.auth-only.json](test_data/TD-TC-009371.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009371.step2.completion.json](test_data/TD-TC-009371.step2.completion.json) |
| TC-009372 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Author | Valid flow | Positive | pending_sme | p.545; p.545; p.546 | 1 | Authorization Only | [TD-TC-009372.step1.auth-only.json](test_data/TD-TC-009372.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009372.step2.completion.json](test_data/TD-TC-009372.step2.completion.json) |
|  |  |  |  |  | 3 | Purchase Reversal | [TD-TC-009372.step3.reversal.json](test_data/TD-TC-009372.step3.reversal.json) |
| TC-009373 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Author | Valid flow | Positive | pending_sme | p.545; p.545; p.39 | 1 | Authorization Only | [TD-TC-009373.step1.auth-only.json](test_data/TD-TC-009373.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009373.step2.completion.json](test_data/TD-TC-009373.step2.completion.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009373.step3.timeout-reversal.json](test_data/TD-TC-009373.step3.timeout-reversal.json) |
| TC-009374 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Author | Valid flow | Positive | pending_sme | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009374.step1.auth-only.json](test_data/TD-TC-009374.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009374.step2.completion.json](test_data/TD-TC-009374.step2.completion.json) |
| TC-009375 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Author | Valid flow | Positive | pending_sme | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009375.step1.auth-only.json](test_data/TD-TC-009375.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009375.step2.completion.json](test_data/TD-TC-009375.step2.completion.json) |
| TC-009376 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Author | Valid flow | Positive | pending_sme | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Authorization Only | [TD-TC-009376.step1.auth-only.json](test_data/TD-TC-009376.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009376.step2.cancellation.json](test_data/TD-TC-009376.step2.cancellation.json) |
| TC-009377 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Author | Valid flow | Positive | pending_sme | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Authorization Only | [TD-TC-009377.step1.auth-only.json](test_data/TD-TC-009377.step1.auth-only.json) |
|  |  |  |  |  | 2 | Authorization Only | [TD-TC-009377.step2.split-tender.json](test_data/TD-TC-009377.step2.split-tender.json) |
| TC-009378 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Author | Invalid state transition | Negative | pending_sme | p.546; p.511; p.83 | 1 | Authorization Only | [TD-TC-009378.step1.auth-only.json](test_data/TD-TC-009378.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009378.step2.cancellation.json](test_data/TD-TC-009378.step2.cancellation.json) |
|  |  |  |  |  | 3 | Cancellation | [TD-TC-009378.step3.cancellation.json](test_data/TD-TC-009378.step3.cancellation.json) |
| TC-009379 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Author | Time-based | Positive | pending_sme | BR-85-2 p.85; p.511; p.83 | 1 | Authorization Only | [TD-TC-009379.step1.auth-only.json](test_data/TD-TC-009379.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009379.step2.cancellation.json](test_data/TD-TC-009379.step2.cancellation.json) |
| TC-009380 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Author | Running total / state | Positive | pending_sme | p.546; p.368; BR-181-1 p.181 | 1 | Authorization Only | [TD-TC-009380.step1.auth-only.json](test_data/TD-TC-009380.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009380.step2.cancellation.json](test_data/TD-TC-009380.step2.cancellation.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009380.step3.totals.json](test_data/TD-TC-009380.step3.totals.json) |
| TC-009381 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Author | Running total / state | Positive | pending_sme | p.545; BR-181-1 p.181; BR-183-1 p.183 | 1 | Authorization Only | [TD-TC-009381.step1.auth-only.json](test_data/TD-TC-009381.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009381.step2.completion.json](test_data/TD-TC-009381.step2.completion.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009381.step3.totals.json](test_data/TD-TC-009381.step3.totals.json) |
| TC-009382 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Author | Running total / state | Positive | pending_sme | p.545; BR-181-1 p.181; BR-183-1 p.183 | 1 | Authorization Only | [TD-TC-009382.step1.auth-only.json](test_data/TD-TC-009382.step1.auth-only.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-009382.step2.totals.json](test_data/TD-TC-009382.step2.totals.json) |
| TC-009383 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Author | Response / oracle check | Negative | pending_sme | p.545; BR-409-1 p.409; BR-368-2 p.368 | 1 | Authorization Only | [TD-TC-009383.step1.auth-only.json](test_data/TD-TC-009383.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009383.step2.completion.json](test_data/TD-TC-009383.step2.completion.json) |
| TC-009384 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Author | Response / oracle check | Negative | pending_sme | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009384.json](test_data/TD-TC-009384.json) |

### SC-ATL105-C18E6DCC - BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device @ General Retail · unattended CAT
- Status: unconfirmed; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-DF6AFFE2 - BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device @ Hospitality · attended POS
- Status: unconfirmed; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009548 BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Contactless Mobile Commerce Device | Happy path | Positive | pending_sme | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009548.json](test_data/TD-TC-009548.json) |
| TC-009549 BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Contactless Mobile Commerce Device | Response / oracle check | Negative | pending_sme | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009549.json](test_data/TD-TC-009549.json) |

### SC-ATL105-EDC8B5AD - BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device @ Hospitality · unattended CAT
- Status: unconfirmed; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-CAEE4401 - BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device @ Petroleum · attended POS
- Status: unconfirmed; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009585 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Contactless Mobile Commerce Device A | Happy path | Positive | pending_sme | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009585.json](test_data/TD-TC-009585.json) |
| TC-009586 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Contactless Mobile Commerce Device A | Response / oracle check | Negative | pending_sme | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009586.json](test_data/TD-TC-009586.json) |

### SC-ATL105-21D68F83 - BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device @ Petroleum · unattended CAT (fuel machine)
- Status: unconfirmed; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009669 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device A | Happy path | Positive | pending_sme | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009669.json](test_data/TD-TC-009669.json) |
| TC-009670 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device A | Valid flow | Positive | pending_sme | p.546; p.368; BR-85-10 p.85 | 1 | Authorization Only | [TD-TC-009670.step1.auth-only.json](test_data/TD-TC-009670.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009670.step2.cancellation.json](test_data/TD-TC-009670.step2.cancellation.json) |
| TC-009671 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device A | Valid flow | Positive | pending_sme | p.545; BR-409-1 p.409; BR-368-2 p.368 | 1 | Authorization Only | [TD-TC-009671.step1.auth-only.json](test_data/TD-TC-009671.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009671.step2.completion.json](test_data/TD-TC-009671.step2.completion.json) |
| TC-009672 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device A | Valid flow | Positive | pending_sme | p.545; p.545; p.39 | 1 | Authorization Only | [TD-TC-009672.step1.auth-only.json](test_data/TD-TC-009672.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009672.step2.completion.json](test_data/TD-TC-009672.step2.completion.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009672.step3.timeout-reversal.json](test_data/TD-TC-009672.step3.timeout-reversal.json) |
| TC-009673 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device A | Valid flow | Positive | pending_sme | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009673.step1.auth-only.json](test_data/TD-TC-009673.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009673.step2.completion.json](test_data/TD-TC-009673.step2.completion.json) |
| TC-009674 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device A | Valid flow | Positive | pending_sme | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009674.step1.auth-only.json](test_data/TD-TC-009674.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009674.step2.completion.json](test_data/TD-TC-009674.step2.completion.json) |
| TC-009675 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device A | Valid flow | Positive | pending_sme | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Authorization Only | [TD-TC-009675.step1.auth-only.json](test_data/TD-TC-009675.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009675.step2.cancellation.json](test_data/TD-TC-009675.step2.cancellation.json) |
| TC-009676 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device A | Valid flow | Positive | pending_sme | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Authorization Only | [TD-TC-009676.step1.auth-only.json](test_data/TD-TC-009676.step1.auth-only.json) |
|  |  |  |  |  | 2 | Authorization Only | [TD-TC-009676.step2.split-tender.json](test_data/TD-TC-009676.step2.split-tender.json) |
| TC-009677 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device A | Invalid state transition | Negative | pending_sme | p.546; p.511; p.83 | 1 | Authorization Only | [TD-TC-009677.step1.auth-only.json](test_data/TD-TC-009677.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009677.step2.cancellation.json](test_data/TD-TC-009677.step2.cancellation.json) |
|  |  |  |  |  | 3 | Cancellation | [TD-TC-009677.step3.cancellation.json](test_data/TD-TC-009677.step3.cancellation.json) |
| TC-009678 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device A | Response / oracle check | Negative | pending_sme | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009678.json](test_data/TD-TC-009678.json) |

### SC-ATL105-F8DAF225 - BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device @ Supermarket · attended POS
- Status: unconfirmed; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-9B6B9609 - BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device @ Supermarket · unattended CAT
- Status: unconfirmed; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-5E1067FA - BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device @ Utilities · attended POS
- Status: unconfirmed; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-A5669F4B - BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device @ Utilities · unattended CAT
- Status: unconfirmed; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-0DFDDDDF - BUYPASS ATL105 MasterCard Credit Authorization Only – Credential on File @ Credential on File · customer present; card not present
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009343 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only → a | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009343.json](test_data/TD-TC-009343.json) |
| TC-009344 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only wit | Happy path | Positive | needs_client_input | BR-628-2 p.628; p.511; p.83 | 1 | Authorization Only | [TD-TC-009344.json](test_data/TD-TC-009344.json) |
| TC-009345 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, th | Single rule broken | Negative | needs_client_input | p.546; p.368; BR-85-10 p.85 | 1 | Authorization Only | [TD-TC-009345.step1.auth-only.json](test_data/TD-TC-009345.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009345.step2.cancellation.json](test_data/TD-TC-009345.step2.cancellation.json) |
| TC-009346 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, th | Single rule broken | Negative | needs_client_input | p.546; p.368; p.511 | 1 | Authorization Only | [TD-TC-009346.step1.auth-only.json](test_data/TD-TC-009346.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009346.step2.cancellation.json](test_data/TD-TC-009346.step2.cancellation.json) |
| TC-009347 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, th | Single rule broken | Negative | needs_client_input | p.545; BR-409-1 p.409; BR-409-2 p.409 | 1 | Authorization Only | [TD-TC-009347.step1.auth-only.json](test_data/TD-TC-009347.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009347.step2.completion.json](test_data/TD-TC-009347.step2.completion.json) |
| TC-009348 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, th | Single rule broken | Negative | needs_client_input | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009348.step1.auth-only.json](test_data/TD-TC-009348.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009348.step2.completion.json](test_data/TD-TC-009348.step2.completion.json) |
| TC-009349 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, th | Valid flow | Positive | needs_client_input | p.546; p.368; BR-85-10 p.85 | 1 | Authorization Only | [TD-TC-009349.step1.auth-only.json](test_data/TD-TC-009349.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009349.step2.cancellation.json](test_data/TD-TC-009349.step2.cancellation.json) |
| TC-009350 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, th | Valid flow | Positive | needs_client_input | p.545; BR-409-1 p.409; BR-368-2 p.368 | 1 | Authorization Only | [TD-TC-009350.step1.auth-only.json](test_data/TD-TC-009350.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009350.step2.completion.json](test_data/TD-TC-009350.step2.completion.json) |
| TC-009351 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, th | Valid flow | Positive | needs_client_input | p.545; p.545; p.546 | 1 | Authorization Only | [TD-TC-009351.step1.auth-only.json](test_data/TD-TC-009351.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009351.step2.completion.json](test_data/TD-TC-009351.step2.completion.json) |
|  |  |  |  |  | 3 | Purchase Reversal | [TD-TC-009351.step3.reversal.json](test_data/TD-TC-009351.step3.reversal.json) |
| TC-009352 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, th | Valid flow | Positive | needs_client_input | p.545; p.545; p.39 | 1 | Authorization Only | [TD-TC-009352.step1.auth-only.json](test_data/TD-TC-009352.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009352.step2.completion.json](test_data/TD-TC-009352.step2.completion.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009352.step3.timeout-reversal.json](test_data/TD-TC-009352.step3.timeout-reversal.json) |
| TC-009353 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, th | Valid flow | Positive | needs_client_input | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009353.step1.auth-only.json](test_data/TD-TC-009353.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009353.step2.completion.json](test_data/TD-TC-009353.step2.completion.json) |
| TC-009354 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, th | Valid flow | Positive | needs_client_input | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009354.step1.auth-only.json](test_data/TD-TC-009354.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009354.step2.completion.json](test_data/TD-TC-009354.step2.completion.json) |
| TC-009355 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, th | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Authorization Only | [TD-TC-009355.step1.auth-only.json](test_data/TD-TC-009355.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009355.step2.cancellation.json](test_data/TD-TC-009355.step2.cancellation.json) |
| TC-009356 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, th | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Authorization Only | [TD-TC-009356.step1.auth-only.json](test_data/TD-TC-009356.step1.auth-only.json) |
|  |  |  |  |  | 2 | Authorization Only | [TD-TC-009356.step2.split-tender.json](test_data/TD-TC-009356.step2.split-tender.json) |
| TC-009357 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, th | Invalid state transition | Negative | needs_client_input | p.546; p.511; p.83 | 1 | Authorization Only | [TD-TC-009357.step1.auth-only.json](test_data/TD-TC-009357.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009357.step2.cancellation.json](test_data/TD-TC-009357.step2.cancellation.json) |
|  |  |  |  |  | 3 | Cancellation | [TD-TC-009357.step3.cancellation.json](test_data/TD-TC-009357.step3.cancellation.json) |
| TC-009358 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, th | Time-based | Positive | requires_review | BR-85-3 p.85; p.511; p.83 | 1 | Authorization Only | [TD-TC-009358.step1.auth-only.json](test_data/TD-TC-009358.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009358.step2.cancellation.json](test_data/TD-TC-009358.step2.cancellation.json) |
| TC-009359 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, th | Running total / state | Positive | requires_review | p.546; p.368; BR-181-1 p.181 | 1 | Authorization Only | [TD-TC-009359.step1.auth-only.json](test_data/TD-TC-009359.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009359.step2.cancellation.json](test_data/TD-TC-009359.step2.cancellation.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009359.step3.totals.json](test_data/TD-TC-009359.step3.totals.json) |
| TC-009360 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, th | Running total / state | Positive | requires_review | p.545; BR-181-1 p.181; BR-183-1 p.183 | 1 | Authorization Only | [TD-TC-009360.step1.auth-only.json](test_data/TD-TC-009360.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009360.step2.completion.json](test_data/TD-TC-009360.step2.completion.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009360.step3.totals.json](test_data/TD-TC-009360.step3.totals.json) |
| TC-009361 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, th | Running total / state | Positive | requires_review | p.545; BR-181-1 p.181; BR-183-1 p.183 | 1 | Authorization Only | [TD-TC-009361.step1.auth-only.json](test_data/TD-TC-009361.step1.auth-only.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-009361.step2.totals.json](test_data/TD-TC-009361.step2.totals.json) |
| TC-009362 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, th | Response / oracle check | Negative | needs_client_input | p.545; BR-409-1 p.409; BR-368-2 p.368 | 1 | Authorization Only | [TD-TC-009362.step1.auth-only.json](test_data/TD-TC-009362.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009362.step2.completion.json](test_data/TD-TC-009362.step2.completion.json) |
| TC-009363 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only (ca | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009363.json](test_data/TD-TC-009363.json) |

### SC-ATL105-48F4A035 - BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip @ General Retail · attended POS
- Status: valid; context status: general; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009207 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only → app | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009207.json](test_data/TD-TC-009207.json) |
| TC-009208 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only with  | Happy path | Positive | needs_client_input | BR-628-2 p.628; p.511; p.83 | 1 | Authorization Only | [TD-TC-009208.json](test_data/TD-TC-009208.json) |
| TC-009209 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then | Single rule broken | Negative | needs_client_input | p.546; p.368; BR-85-10 p.85 | 1 | Authorization Only | [TD-TC-009209.step1.auth-only.json](test_data/TD-TC-009209.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009209.step2.cancellation.json](test_data/TD-TC-009209.step2.cancellation.json) |
| TC-009210 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then | Single rule broken | Negative | needs_client_input | p.546; p.368; p.511 | 1 | Authorization Only | [TD-TC-009210.step1.auth-only.json](test_data/TD-TC-009210.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009210.step2.cancellation.json](test_data/TD-TC-009210.step2.cancellation.json) |
| TC-009211 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then | Single rule broken | Negative | needs_client_input | p.545; BR-409-1 p.409; BR-409-2 p.409 | 1 | Authorization Only | [TD-TC-009211.step1.auth-only.json](test_data/TD-TC-009211.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009211.step2.completion.json](test_data/TD-TC-009211.step2.completion.json) |
| TC-009212 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then | Single rule broken | Negative | needs_client_input | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009212.step1.auth-only.json](test_data/TD-TC-009212.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009212.step2.completion.json](test_data/TD-TC-009212.step2.completion.json) |
| TC-009213 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then | Valid flow | Positive | needs_client_input | p.546; p.368; BR-85-10 p.85 | 1 | Authorization Only | [TD-TC-009213.step1.auth-only.json](test_data/TD-TC-009213.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009213.step2.cancellation.json](test_data/TD-TC-009213.step2.cancellation.json) |
| TC-009214 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then | Valid flow | Positive | needs_client_input | p.545; BR-409-1 p.409; BR-368-2 p.368 | 1 | Authorization Only | [TD-TC-009214.step1.auth-only.json](test_data/TD-TC-009214.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009214.step2.completion.json](test_data/TD-TC-009214.step2.completion.json) |
| TC-009215 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then | Valid flow | Positive | needs_client_input | p.545; p.545; p.546 | 1 | Authorization Only | [TD-TC-009215.step1.auth-only.json](test_data/TD-TC-009215.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009215.step2.completion.json](test_data/TD-TC-009215.step2.completion.json) |
|  |  |  |  |  | 3 | Purchase Reversal | [TD-TC-009215.step3.reversal.json](test_data/TD-TC-009215.step3.reversal.json) |
| TC-009216 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then | Valid flow | Positive | needs_client_input | p.545; p.545; p.39 | 1 | Authorization Only | [TD-TC-009216.step1.auth-only.json](test_data/TD-TC-009216.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009216.step2.completion.json](test_data/TD-TC-009216.step2.completion.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009216.step3.timeout-reversal.json](test_data/TD-TC-009216.step3.timeout-reversal.json) |
| TC-009217 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then | Valid flow | Positive | needs_client_input | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009217.step1.auth-only.json](test_data/TD-TC-009217.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009217.step2.completion.json](test_data/TD-TC-009217.step2.completion.json) |
| TC-009218 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then | Valid flow | Positive | needs_client_input | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009218.step1.auth-only.json](test_data/TD-TC-009218.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009218.step2.completion.json](test_data/TD-TC-009218.step2.completion.json) |
| TC-009219 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Authorization Only | [TD-TC-009219.step1.auth-only.json](test_data/TD-TC-009219.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009219.step2.cancellation.json](test_data/TD-TC-009219.step2.cancellation.json) |
| TC-009220 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Authorization Only | [TD-TC-009220.step1.auth-only.json](test_data/TD-TC-009220.step1.auth-only.json) |
|  |  |  |  |  | 2 | Authorization Only | [TD-TC-009220.step2.split-tender.json](test_data/TD-TC-009220.step2.split-tender.json) |
| TC-009221 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then | Valid flow | Positive | needs_client_input | p.545; p.583; p.511 | 1 | Authorization Only | [TD-TC-009221.step1.auth-only.json](test_data/TD-TC-009221.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009221.step2.completion.json](test_data/TD-TC-009221.step2.completion.json) |
| TC-009222 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then | Valid flow | Positive | needs_client_input | p.545; p.583; p.511 | 1 | Authorization Only | [TD-TC-009222.step1.auth-only.json](test_data/TD-TC-009222.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009222.step2.completion.json](test_data/TD-TC-009222.step2.completion.json) |
| TC-009223 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then | Invalid state transition | Negative | needs_client_input | p.546; p.511; p.83 | 1 | Authorization Only | [TD-TC-009223.step1.auth-only.json](test_data/TD-TC-009223.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009223.step2.cancellation.json](test_data/TD-TC-009223.step2.cancellation.json) |
|  |  |  |  |  | 3 | Cancellation | [TD-TC-009223.step3.cancellation.json](test_data/TD-TC-009223.step3.cancellation.json) |
| TC-009224 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then | Time-based | Positive | requires_review | BR-85-2 p.85; p.511; p.83 | 1 | Authorization Only | [TD-TC-009224.step1.auth-only.json](test_data/TD-TC-009224.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009224.step2.cancellation.json](test_data/TD-TC-009224.step2.cancellation.json) |
| TC-009225 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then | Running total / state | Positive | requires_review | p.546; p.368; BR-181-1 p.181 | 1 | Authorization Only | [TD-TC-009225.step1.auth-only.json](test_data/TD-TC-009225.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009225.step2.cancellation.json](test_data/TD-TC-009225.step2.cancellation.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009225.step3.totals.json](test_data/TD-TC-009225.step3.totals.json) |
| TC-009226 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then | Running total / state | Positive | requires_review | p.545; BR-181-1 p.181; BR-183-1 p.183 | 1 | Authorization Only | [TD-TC-009226.step1.auth-only.json](test_data/TD-TC-009226.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009226.step2.completion.json](test_data/TD-TC-009226.step2.completion.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009226.step3.totals.json](test_data/TD-TC-009226.step3.totals.json) |
| TC-009227 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then | Running total / state | Positive | requires_review | p.545; BR-181-1 p.181; BR-183-1 p.183 | 1 | Authorization Only | [TD-TC-009227.step1.auth-only.json](test_data/TD-TC-009227.step1.auth-only.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-009227.step2.totals.json](test_data/TD-TC-009227.step2.totals.json) |
| TC-009228 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only on a  | Interaction (pairwise) | Positive | needs_client_input | p.545; BR-83-2 p.83; p.511 | 1 | Authorization Only | [TD-TC-009228.json](test_data/TD-TC-009228.json) |
| TC-009229 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then | Response / oracle check | Negative | needs_client_input | p.545; BR-409-1 p.409; BR-368-2 p.368 | 1 | Authorization Only | [TD-TC-009229.step1.auth-only.json](test_data/TD-TC-009229.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009229.step2.completion.json](test_data/TD-TC-009229.step2.completion.json) |
| TC-009230 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only (card | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009230.json](test_data/TD-TC-009230.json) |
| TC-009718 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only Parti | Single rule broken | Negative | needs_client_input | BR-89-3 p.89; BR-89-5 p.89; BR-89-10 p.89 | 1 |  | [TD-TC-009718.json](test_data/TD-TC-009718.json) |
| TC-009720 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only Requi | Single rule broken | Negative | needs_client_input | BR-639-2 p.639; p.477 | 1 |  | [TD-TC-009720.json](test_data/TD-TC-009720.json) |
| TC-009730 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only Varia | Single rule broken | Negative | needs_client_input | BR-149-1 p.149; BR-146-2 p.146; BR-147-1 p.147 | 1 |  | [TD-TC-009730.json](test_data/TD-TC-009730.json) |

### SC-ATL105-5ED2613B - BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip @ General Retail · unattended CAT
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-BC90B09B - BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip @ Hospitality · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009536 BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS EMV Contact Chip Authorization Onl | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009536.json](test_data/TD-TC-009536.json) |
| TC-009537 BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS EMV Contact Chip Authorization Onl | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009537.json](test_data/TD-TC-009537.json) |

### SC-ATL105-99B31463 - BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip @ Hospitality · unattended CAT
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-677D33AA - BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip @ Petroleum · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009573 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS EMV Contact Chip Authorization Only  | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009573.json](test_data/TD-TC-009573.json) |
| TC-009574 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS EMV Contact Chip Authorization Only  | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009574.json](test_data/TD-TC-009574.json) |

### SC-ATL105-A210C900 - BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip @ Petroleum · unattended CAT (fuel machine)
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009621 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only  | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009621.json](test_data/TD-TC-009621.json) |
| TC-009622 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, | Valid flow | Positive | needs_client_input | p.546; p.368; BR-85-10 p.85 | 1 | Authorization Only | [TD-TC-009622.step1.auth-only.json](test_data/TD-TC-009622.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009622.step2.cancellation.json](test_data/TD-TC-009622.step2.cancellation.json) |
| TC-009623 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, | Valid flow | Positive | needs_client_input | p.545; BR-409-1 p.409; BR-368-2 p.368 | 1 | Authorization Only | [TD-TC-009623.step1.auth-only.json](test_data/TD-TC-009623.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009623.step2.completion.json](test_data/TD-TC-009623.step2.completion.json) |
| TC-009624 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, | Valid flow | Positive | needs_client_input | p.545; p.545; p.39 | 1 | Authorization Only | [TD-TC-009624.step1.auth-only.json](test_data/TD-TC-009624.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009624.step2.completion.json](test_data/TD-TC-009624.step2.completion.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009624.step3.timeout-reversal.json](test_data/TD-TC-009624.step3.timeout-reversal.json) |
| TC-009625 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, | Valid flow | Positive | needs_client_input | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009625.step1.auth-only.json](test_data/TD-TC-009625.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009625.step2.completion.json](test_data/TD-TC-009625.step2.completion.json) |
| TC-009626 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, | Valid flow | Positive | needs_client_input | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009626.step1.auth-only.json](test_data/TD-TC-009626.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009626.step2.completion.json](test_data/TD-TC-009626.step2.completion.json) |
| TC-009627 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Authorization Only | [TD-TC-009627.step1.auth-only.json](test_data/TD-TC-009627.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009627.step2.cancellation.json](test_data/TD-TC-009627.step2.cancellation.json) |
| TC-009628 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Authorization Only | [TD-TC-009628.step1.auth-only.json](test_data/TD-TC-009628.step1.auth-only.json) |
|  |  |  |  |  | 2 | Authorization Only | [TD-TC-009628.step2.split-tender.json](test_data/TD-TC-009628.step2.split-tender.json) |
| TC-009629 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, | Valid flow | Positive | needs_client_input | p.545; p.583; p.511 | 1 | Authorization Only | [TD-TC-009629.step1.auth-only.json](test_data/TD-TC-009629.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009629.step2.completion.json](test_data/TD-TC-009629.step2.completion.json) |
| TC-009630 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, | Valid flow | Positive | needs_client_input | p.545; p.583; p.511 | 1 | Authorization Only | [TD-TC-009630.step1.auth-only.json](test_data/TD-TC-009630.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009630.step2.completion.json](test_data/TD-TC-009630.step2.completion.json) |
| TC-009631 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, | Invalid state transition | Negative | needs_client_input | p.546; p.511; p.83 | 1 | Authorization Only | [TD-TC-009631.step1.auth-only.json](test_data/TD-TC-009631.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009631.step2.cancellation.json](test_data/TD-TC-009631.step2.cancellation.json) |
|  |  |  |  |  | 3 | Cancellation | [TD-TC-009631.step3.cancellation.json](test_data/TD-TC-009631.step3.cancellation.json) |
| TC-009632 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only  | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009632.json](test_data/TD-TC-009632.json) |
| TC-009726 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only  | Single rule broken | Negative | needs_client_input | BR-BUYPASS-PIPS-185-2 p.185; p.382 | 1 |  | [TD-TC-009726.json](test_data/TD-TC-009726.json) |

### SC-ATL105-9D599CDE - BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip @ Supermarket · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-EC6265FA - BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip @ Supermarket · unattended CAT
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-79111A1A - BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip @ Utilities · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-A86DCAB0 - BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip @ Utilities · unattended CAT
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-6FE1F1D1 - BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip @ General Retail · attended POS
- Status: valid; context status: general; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009231 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only → | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009231.json](test_data/TD-TC-009231.json) |
| TC-009232 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only w | Happy path | Positive | needs_client_input | BR-628-2 p.628; p.511; p.83 | 1 | Authorization Only | [TD-TC-009232.json](test_data/TD-TC-009232.json) |
| TC-009233 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only,  | Single rule broken | Negative | needs_client_input | p.546; p.368; BR-85-10 p.85 | 1 | Authorization Only | [TD-TC-009233.step1.auth-only.json](test_data/TD-TC-009233.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009233.step2.cancellation.json](test_data/TD-TC-009233.step2.cancellation.json) |
| TC-009234 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only,  | Single rule broken | Negative | needs_client_input | p.546; p.368; p.511 | 1 | Authorization Only | [TD-TC-009234.step1.auth-only.json](test_data/TD-TC-009234.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009234.step2.cancellation.json](test_data/TD-TC-009234.step2.cancellation.json) |
| TC-009235 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only,  | Single rule broken | Negative | needs_client_input | p.545; BR-409-1 p.409; BR-409-2 p.409 | 1 | Authorization Only | [TD-TC-009235.step1.auth-only.json](test_data/TD-TC-009235.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009235.step2.completion.json](test_data/TD-TC-009235.step2.completion.json) |
| TC-009236 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only,  | Single rule broken | Negative | needs_client_input | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009236.step1.auth-only.json](test_data/TD-TC-009236.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009236.step2.completion.json](test_data/TD-TC-009236.step2.completion.json) |
| TC-009237 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only,  | Valid flow | Positive | needs_client_input | p.546; p.368; BR-85-10 p.85 | 1 | Authorization Only | [TD-TC-009237.step1.auth-only.json](test_data/TD-TC-009237.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009237.step2.cancellation.json](test_data/TD-TC-009237.step2.cancellation.json) |
| TC-009238 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only,  | Valid flow | Positive | needs_client_input | p.545; BR-409-1 p.409; BR-368-2 p.368 | 1 | Authorization Only | [TD-TC-009238.step1.auth-only.json](test_data/TD-TC-009238.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009238.step2.completion.json](test_data/TD-TC-009238.step2.completion.json) |
| TC-009239 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only,  | Valid flow | Positive | needs_client_input | p.545; p.545; p.546 | 1 | Authorization Only | [TD-TC-009239.step1.auth-only.json](test_data/TD-TC-009239.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009239.step2.completion.json](test_data/TD-TC-009239.step2.completion.json) |
|  |  |  |  |  | 3 | Purchase Reversal | [TD-TC-009239.step3.reversal.json](test_data/TD-TC-009239.step3.reversal.json) |
| TC-009240 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only,  | Valid flow | Positive | needs_client_input | p.545; p.545; p.39 | 1 | Authorization Only | [TD-TC-009240.step1.auth-only.json](test_data/TD-TC-009240.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009240.step2.completion.json](test_data/TD-TC-009240.step2.completion.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009240.step3.timeout-reversal.json](test_data/TD-TC-009240.step3.timeout-reversal.json) |
| TC-009241 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only,  | Valid flow | Positive | needs_client_input | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009241.step1.auth-only.json](test_data/TD-TC-009241.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009241.step2.completion.json](test_data/TD-TC-009241.step2.completion.json) |
| TC-009242 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only,  | Valid flow | Positive | needs_client_input | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009242.step1.auth-only.json](test_data/TD-TC-009242.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009242.step2.completion.json](test_data/TD-TC-009242.step2.completion.json) |
| TC-009243 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only,  | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Authorization Only | [TD-TC-009243.step1.auth-only.json](test_data/TD-TC-009243.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009243.step2.cancellation.json](test_data/TD-TC-009243.step2.cancellation.json) |
| TC-009244 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only,  | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Authorization Only | [TD-TC-009244.step1.auth-only.json](test_data/TD-TC-009244.step1.auth-only.json) |
|  |  |  |  |  | 2 | Authorization Only | [TD-TC-009244.step2.split-tender.json](test_data/TD-TC-009244.step2.split-tender.json) |
| TC-009245 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only,  | Valid flow | Positive | needs_client_input | p.545; p.583; p.511 | 1 | Authorization Only | [TD-TC-009245.step1.auth-only.json](test_data/TD-TC-009245.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009245.step2.completion.json](test_data/TD-TC-009245.step2.completion.json) |
| TC-009246 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only,  | Valid flow | Positive | needs_client_input | p.545; p.583; p.511 | 1 | Authorization Only | [TD-TC-009246.step1.auth-only.json](test_data/TD-TC-009246.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009246.step2.completion.json](test_data/TD-TC-009246.step2.completion.json) |
| TC-009247 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only,  | Invalid state transition | Negative | needs_client_input | p.546; p.511; p.83 | 1 | Authorization Only | [TD-TC-009247.step1.auth-only.json](test_data/TD-TC-009247.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009247.step2.cancellation.json](test_data/TD-TC-009247.step2.cancellation.json) |
|  |  |  |  |  | 3 | Cancellation | [TD-TC-009247.step3.cancellation.json](test_data/TD-TC-009247.step3.cancellation.json) |
| TC-009248 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only,  | Time-based | Positive | requires_review | BR-85-2 p.85; p.511; p.83 | 1 | Authorization Only | [TD-TC-009248.step1.auth-only.json](test_data/TD-TC-009248.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009248.step2.cancellation.json](test_data/TD-TC-009248.step2.cancellation.json) |
| TC-009249 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only,  | Running total / state | Positive | requires_review | p.546; p.368; BR-181-1 p.181 | 1 | Authorization Only | [TD-TC-009249.step1.auth-only.json](test_data/TD-TC-009249.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009249.step2.cancellation.json](test_data/TD-TC-009249.step2.cancellation.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009249.step3.totals.json](test_data/TD-TC-009249.step3.totals.json) |
| TC-009250 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only,  | Running total / state | Positive | requires_review | p.545; BR-181-1 p.181; BR-183-1 p.183 | 1 | Authorization Only | [TD-TC-009250.step1.auth-only.json](test_data/TD-TC-009250.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009250.step2.completion.json](test_data/TD-TC-009250.step2.completion.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009250.step3.totals.json](test_data/TD-TC-009250.step3.totals.json) |
| TC-009251 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only,  | Running total / state | Positive | requires_review | p.545; BR-181-1 p.181; BR-183-1 p.183 | 1 | Authorization Only | [TD-TC-009251.step1.auth-only.json](test_data/TD-TC-009251.step1.auth-only.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-009251.step2.totals.json](test_data/TD-TC-009251.step2.totals.json) |
| TC-009252 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only o | Interaction (pairwise) | Positive | needs_client_input | p.545; BR-83-2 p.83; p.511 | 1 | Authorization Only | [TD-TC-009252.json](test_data/TD-TC-009252.json) |
| TC-009253 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only,  | Response / oracle check | Negative | needs_client_input | p.545; BR-409-1 p.409; BR-368-2 p.368 | 1 | Authorization Only | [TD-TC-009253.step1.auth-only.json](test_data/TD-TC-009253.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009253.step2.completion.json](test_data/TD-TC-009253.step2.completion.json) |
| TC-009254 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only ( | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009254.json](test_data/TD-TC-009254.json) |

### SC-ATL105-70B0E17B - BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip @ General Retail · unattended CAT
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-4E91C0CE - BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip @ Hospitality · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009538 BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS EMV Contactless Chip Authorization | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009538.json](test_data/TD-TC-009538.json) |
| TC-009539 BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS EMV Contactless Chip Authorization | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009539.json](test_data/TD-TC-009539.json) |

### SC-ATL105-86BADD94 - BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip @ Hospitality · unattended CAT
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-7BE85284 - BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip @ Petroleum · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009575 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS EMV Contactless Chip Authorization O | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009575.json](test_data/TD-TC-009575.json) |
| TC-009576 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS EMV Contactless Chip Authorization O | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009576.json](test_data/TD-TC-009576.json) |

### SC-ATL105-C1D2F2DB - BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine)
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009633 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization O | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009633.json](test_data/TD-TC-009633.json) |
| TC-009634 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization O | Valid flow | Positive | needs_client_input | p.546; p.368; BR-85-10 p.85 | 1 | Authorization Only | [TD-TC-009634.step1.auth-only.json](test_data/TD-TC-009634.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009634.step2.cancellation.json](test_data/TD-TC-009634.step2.cancellation.json) |
| TC-009635 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization O | Valid flow | Positive | needs_client_input | p.545; BR-409-1 p.409; BR-368-2 p.368 | 1 | Authorization Only | [TD-TC-009635.step1.auth-only.json](test_data/TD-TC-009635.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009635.step2.completion.json](test_data/TD-TC-009635.step2.completion.json) |
| TC-009636 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization O | Valid flow | Positive | needs_client_input | p.545; p.545; p.39 | 1 | Authorization Only | [TD-TC-009636.step1.auth-only.json](test_data/TD-TC-009636.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009636.step2.completion.json](test_data/TD-TC-009636.step2.completion.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009636.step3.timeout-reversal.json](test_data/TD-TC-009636.step3.timeout-reversal.json) |
| TC-009637 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization O | Valid flow | Positive | needs_client_input | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009637.step1.auth-only.json](test_data/TD-TC-009637.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009637.step2.completion.json](test_data/TD-TC-009637.step2.completion.json) |
| TC-009638 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization O | Valid flow | Positive | needs_client_input | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009638.step1.auth-only.json](test_data/TD-TC-009638.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009638.step2.completion.json](test_data/TD-TC-009638.step2.completion.json) |
| TC-009639 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization O | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Authorization Only | [TD-TC-009639.step1.auth-only.json](test_data/TD-TC-009639.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009639.step2.cancellation.json](test_data/TD-TC-009639.step2.cancellation.json) |
| TC-009640 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization O | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Authorization Only | [TD-TC-009640.step1.auth-only.json](test_data/TD-TC-009640.step1.auth-only.json) |
|  |  |  |  |  | 2 | Authorization Only | [TD-TC-009640.step2.split-tender.json](test_data/TD-TC-009640.step2.split-tender.json) |
| TC-009641 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization O | Valid flow | Positive | needs_client_input | p.545; p.583; p.511 | 1 | Authorization Only | [TD-TC-009641.step1.auth-only.json](test_data/TD-TC-009641.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009641.step2.completion.json](test_data/TD-TC-009641.step2.completion.json) |
| TC-009642 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization O | Valid flow | Positive | needs_client_input | p.545; p.583; p.511 | 1 | Authorization Only | [TD-TC-009642.step1.auth-only.json](test_data/TD-TC-009642.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009642.step2.completion.json](test_data/TD-TC-009642.step2.completion.json) |
| TC-009643 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization O | Invalid state transition | Negative | needs_client_input | p.546; p.511; p.83 | 1 | Authorization Only | [TD-TC-009643.step1.auth-only.json](test_data/TD-TC-009643.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009643.step2.cancellation.json](test_data/TD-TC-009643.step2.cancellation.json) |
|  |  |  |  |  | 3 | Cancellation | [TD-TC-009643.step3.cancellation.json](test_data/TD-TC-009643.step3.cancellation.json) |
| TC-009644 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization O | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009644.json](test_data/TD-TC-009644.json) |
| TC-009724 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization O | Single rule broken | Negative | needs_client_input | BR-BUYPASS-PIPS-130-3 p.130; BR-BUYPASS-PIPS-140-1 p.140; p.400 | 1 |  | [TD-TC-009724.json](test_data/TD-TC-009724.json) |

### SC-ATL105-9CF93F41 - BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip @ Supermarket · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-2263784C - BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip @ Supermarket · unattended CAT
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-BF0048E4 - BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip @ Utilities · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-616A6FCD - BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip @ Utilities · unattended CAT
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-76F82FFD - BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe @ General Retail · attended POS
- Status: valid; context status: general; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009255 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then  | Happy path | Positive | needs_client_input | p.511; p.83; p.81 | 1 | Authorization Only | [TD-TC-009255.step1.auth-only.json](test_data/TD-TC-009255.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009255.step2.cancellation.json](test_data/TD-TC-009255.step2.cancellation.json) |
| TC-009256 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then  | Happy path | Positive | needs_client_input | p.511; p.83; p.81 | 1 | Authorization Only | [TD-TC-009256.step1.auth-only.json](test_data/TD-TC-009256.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009256.step2.completion.json](test_data/TD-TC-009256.step2.completion.json) |
| TC-009257 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then  | Happy path | Positive | needs_client_input | p.567; p.511; p.83 | 1 | Authorization Only | [TD-TC-009257.step1.auth-only.json](test_data/TD-TC-009257.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009257.step2.cancellation.json](test_data/TD-TC-009257.step2.cancellation.json) |
| TC-009258 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then  | Happy path | Positive | needs_client_input | p.567; p.511; p.83 | 1 | Authorization Only | [TD-TC-009258.step1.auth-only.json](test_data/TD-TC-009258.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009258.step2.completion.json](test_data/TD-TC-009258.step2.completion.json) |
| TC-009259 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only → appr | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009259.json](test_data/TD-TC-009259.json) |
| TC-009260 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only with F | Happy path | Positive | needs_client_input | BR-628-2 p.628; p.511; p.83 | 1 | Authorization Only | [TD-TC-009260.json](test_data/TD-TC-009260.json) |
| TC-009261 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then  | Single rule broken | Negative | needs_client_input | p.546; p.368; BR-85-10 p.85 | 1 | Authorization Only | [TD-TC-009261.step1.auth-only.json](test_data/TD-TC-009261.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009261.step2.cancellation.json](test_data/TD-TC-009261.step2.cancellation.json) |
| TC-009262 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then  | Single rule broken | Negative | needs_client_input | p.546; p.368; p.511 | 1 | Authorization Only | [TD-TC-009262.step1.auth-only.json](test_data/TD-TC-009262.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009262.step2.cancellation.json](test_data/TD-TC-009262.step2.cancellation.json) |
| TC-009263 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then  | Single rule broken | Negative | needs_client_input | p.545; BR-409-1 p.409; BR-409-2 p.409 | 1 | Authorization Only | [TD-TC-009263.step1.auth-only.json](test_data/TD-TC-009263.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009263.step2.completion.json](test_data/TD-TC-009263.step2.completion.json) |
| TC-009264 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then  | Single rule broken | Negative | needs_client_input | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009264.step1.auth-only.json](test_data/TD-TC-009264.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009264.step2.completion.json](test_data/TD-TC-009264.step2.completion.json) |
| TC-009265 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then  | Valid flow | Positive | needs_client_input | p.546; p.368; BR-85-10 p.85 | 1 | Authorization Only | [TD-TC-009265.step1.auth-only.json](test_data/TD-TC-009265.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009265.step2.cancellation.json](test_data/TD-TC-009265.step2.cancellation.json) |
| TC-009266 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then  | Valid flow | Positive | needs_client_input | p.545; BR-409-1 p.409; BR-368-2 p.368 | 1 | Authorization Only | [TD-TC-009266.step1.auth-only.json](test_data/TD-TC-009266.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009266.step2.completion.json](test_data/TD-TC-009266.step2.completion.json) |
| TC-009267 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then  | Valid flow | Positive | needs_client_input | p.545; p.545; p.546 | 1 | Authorization Only | [TD-TC-009267.step1.auth-only.json](test_data/TD-TC-009267.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009267.step2.completion.json](test_data/TD-TC-009267.step2.completion.json) |
|  |  |  |  |  | 3 | Purchase Reversal | [TD-TC-009267.step3.reversal.json](test_data/TD-TC-009267.step3.reversal.json) |
| TC-009268 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then  | Valid flow | Positive | needs_client_input | p.545; p.545; p.39 | 1 | Authorization Only | [TD-TC-009268.step1.auth-only.json](test_data/TD-TC-009268.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009268.step2.completion.json](test_data/TD-TC-009268.step2.completion.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009268.step3.timeout-reversal.json](test_data/TD-TC-009268.step3.timeout-reversal.json) |
| TC-009269 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then  | Valid flow | Positive | needs_client_input | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009269.step1.auth-only.json](test_data/TD-TC-009269.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009269.step2.completion.json](test_data/TD-TC-009269.step2.completion.json) |
| TC-009270 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then  | Valid flow | Positive | needs_client_input | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009270.step1.auth-only.json](test_data/TD-TC-009270.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009270.step2.completion.json](test_data/TD-TC-009270.step2.completion.json) |
| TC-009271 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then  | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Authorization Only | [TD-TC-009271.step1.auth-only.json](test_data/TD-TC-009271.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009271.step2.cancellation.json](test_data/TD-TC-009271.step2.cancellation.json) |
| TC-009272 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then  | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Authorization Only | [TD-TC-009272.step1.auth-only.json](test_data/TD-TC-009272.step1.auth-only.json) |
|  |  |  |  |  | 2 | Authorization Only | [TD-TC-009272.step2.split-tender.json](test_data/TD-TC-009272.step2.split-tender.json) |
| TC-009273 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then  | Invalid state transition | Negative | needs_client_input | p.546; p.511; p.83 | 1 | Authorization Only | [TD-TC-009273.step1.auth-only.json](test_data/TD-TC-009273.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009273.step2.cancellation.json](test_data/TD-TC-009273.step2.cancellation.json) |
|  |  |  |  |  | 3 | Cancellation | [TD-TC-009273.step3.cancellation.json](test_data/TD-TC-009273.step3.cancellation.json) |
| TC-009274 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then  | Time-based | Positive | requires_review | BR-85-2 p.85; p.511; p.83 | 1 | Authorization Only | [TD-TC-009274.step1.auth-only.json](test_data/TD-TC-009274.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009274.step2.cancellation.json](test_data/TD-TC-009274.step2.cancellation.json) |
| TC-009275 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then  | Running total / state | Positive | requires_review | p.546; p.368; BR-181-1 p.181 | 1 | Authorization Only | [TD-TC-009275.step1.auth-only.json](test_data/TD-TC-009275.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009275.step2.cancellation.json](test_data/TD-TC-009275.step2.cancellation.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009275.step3.totals.json](test_data/TD-TC-009275.step3.totals.json) |
| TC-009276 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then  | Running total / state | Positive | requires_review | p.545; BR-181-1 p.181; BR-183-1 p.183 | 1 | Authorization Only | [TD-TC-009276.step1.auth-only.json](test_data/TD-TC-009276.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009276.step2.completion.json](test_data/TD-TC-009276.step2.completion.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009276.step3.totals.json](test_data/TD-TC-009276.step3.totals.json) |
| TC-009277 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then  | Running total / state | Positive | requires_review | p.545; BR-181-1 p.181; BR-183-1 p.183 | 1 | Authorization Only | [TD-TC-009277.step1.auth-only.json](test_data/TD-TC-009277.step1.auth-only.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-009277.step2.totals.json](test_data/TD-TC-009277.step2.totals.json) |
| TC-009278 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then  | Response / oracle check | Negative | needs_client_input | p.545; BR-409-1 p.409; BR-368-2 p.368 | 1 | Authorization Only | [TD-TC-009278.step1.auth-only.json](test_data/TD-TC-009278.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009278.step2.completion.json](test_data/TD-TC-009278.step2.completion.json) |
| TC-009279 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only (card  | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009279.json](test_data/TD-TC-009279.json) |

### SC-ATL105-F651389F - BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe @ General Retail · unattended CAT
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-DE8E9D65 - BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe @ Hospitality · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009540 BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Magnetic Stripe Authorization Only | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009540.json](test_data/TD-TC-009540.json) |
| TC-009541 BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Magnetic Stripe Authorization Only | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009541.json](test_data/TD-TC-009541.json) |

### SC-ATL105-F6F1E237 - BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe @ Hospitality · unattended CAT
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-97DE7FC1 - BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe @ Petroleum · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009577 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Magnetic Stripe Authorization Only → | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009577.json](test_data/TD-TC-009577.json) |
| TC-009578 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Magnetic Stripe Authorization Only ( | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009578.json](test_data/TD-TC-009578.json) |

### SC-ATL105-B261473D - BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe @ Petroleum · unattended CAT (fuel machine)
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009645 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only,  | Happy path | Positive | needs_client_input | p.511; p.83; p.81 | 1 | Authorization Only | [TD-TC-009645.step1.auth-only.json](test_data/TD-TC-009645.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009645.step2.cancellation.json](test_data/TD-TC-009645.step2.cancellation.json) |
| TC-009646 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only,  | Happy path | Positive | needs_client_input | p.511; p.83; p.81 | 1 | Authorization Only | [TD-TC-009646.step1.auth-only.json](test_data/TD-TC-009646.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009646.step2.completion.json](test_data/TD-TC-009646.step2.completion.json) |
| TC-009647 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only,  | Happy path | Positive | needs_client_input | p.567; p.511; p.83 | 1 | Authorization Only | [TD-TC-009647.step1.auth-only.json](test_data/TD-TC-009647.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009647.step2.cancellation.json](test_data/TD-TC-009647.step2.cancellation.json) |
| TC-009648 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only,  | Happy path | Positive | needs_client_input | p.567; p.511; p.83 | 1 | Authorization Only | [TD-TC-009648.step1.auth-only.json](test_data/TD-TC-009648.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009648.step2.completion.json](test_data/TD-TC-009648.step2.completion.json) |
| TC-009649 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only → | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009649.json](test_data/TD-TC-009649.json) |
| TC-009650 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only,  | Valid flow | Positive | needs_client_input | p.546; p.368; BR-85-10 p.85 | 1 | Authorization Only | [TD-TC-009650.step1.auth-only.json](test_data/TD-TC-009650.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009650.step2.cancellation.json](test_data/TD-TC-009650.step2.cancellation.json) |
| TC-009651 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only,  | Valid flow | Positive | needs_client_input | p.545; BR-409-1 p.409; BR-368-2 p.368 | 1 | Authorization Only | [TD-TC-009651.step1.auth-only.json](test_data/TD-TC-009651.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009651.step2.completion.json](test_data/TD-TC-009651.step2.completion.json) |
| TC-009652 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only,  | Valid flow | Positive | needs_client_input | p.545; p.545; p.39 | 1 | Authorization Only | [TD-TC-009652.step1.auth-only.json](test_data/TD-TC-009652.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009652.step2.completion.json](test_data/TD-TC-009652.step2.completion.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009652.step3.timeout-reversal.json](test_data/TD-TC-009652.step3.timeout-reversal.json) |
| TC-009653 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only,  | Valid flow | Positive | needs_client_input | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009653.step1.auth-only.json](test_data/TD-TC-009653.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009653.step2.completion.json](test_data/TD-TC-009653.step2.completion.json) |
| TC-009654 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only,  | Valid flow | Positive | needs_client_input | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009654.step1.auth-only.json](test_data/TD-TC-009654.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009654.step2.completion.json](test_data/TD-TC-009654.step2.completion.json) |
| TC-009655 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only,  | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Authorization Only | [TD-TC-009655.step1.auth-only.json](test_data/TD-TC-009655.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009655.step2.cancellation.json](test_data/TD-TC-009655.step2.cancellation.json) |
| TC-009656 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only,  | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Authorization Only | [TD-TC-009656.step1.auth-only.json](test_data/TD-TC-009656.step1.auth-only.json) |
|  |  |  |  |  | 2 | Authorization Only | [TD-TC-009656.step2.split-tender.json](test_data/TD-TC-009656.step2.split-tender.json) |
| TC-009657 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only,  | Invalid state transition | Negative | needs_client_input | p.546; p.511; p.83 | 1 | Authorization Only | [TD-TC-009657.step1.auth-only.json](test_data/TD-TC-009657.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009657.step2.cancellation.json](test_data/TD-TC-009657.step2.cancellation.json) |
|  |  |  |  |  | 3 | Cancellation | [TD-TC-009657.step3.cancellation.json](test_data/TD-TC-009657.step3.cancellation.json) |
| TC-009658 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only ( | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009658.json](test_data/TD-TC-009658.json) |
| TC-009723 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only R | Single rule broken | Negative | needs_client_input | BR-BUYPASS-PIPS-130-3 p.130; BR-BUYPASS-PIPS-140-1 p.140; p.400 | 1 |  | [TD-TC-009723.json](test_data/TD-TC-009723.json) |

### SC-ATL105-557CF714 - BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe @ Supermarket · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-A905C80E - BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe @ Supermarket · unattended CAT
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-580E8706 - BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe @ Utilities · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-113E712E - BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe @ Utilities · unattended CAT
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-6120DA43 - BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed @ General Retail · attended POS
- Status: valid; context status: general; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009301 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only → appro | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009301.json](test_data/TD-TC-009301.json) |
| TC-009302 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only with Fu | Happy path | Positive | needs_client_input | BR-628-2 p.628; p.511; p.83 | 1 | Authorization Only | [TD-TC-009302.json](test_data/TD-TC-009302.json) |
| TC-009303 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then C | Single rule broken | Negative | needs_client_input | p.546; p.368; BR-85-10 p.85 | 1 | Authorization Only | [TD-TC-009303.step1.auth-only.json](test_data/TD-TC-009303.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009303.step2.cancellation.json](test_data/TD-TC-009303.step2.cancellation.json) |
| TC-009304 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then C | Single rule broken | Negative | needs_client_input | p.546; p.368; p.511 | 1 | Authorization Only | [TD-TC-009304.step1.auth-only.json](test_data/TD-TC-009304.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009304.step2.cancellation.json](test_data/TD-TC-009304.step2.cancellation.json) |
| TC-009305 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then P | Single rule broken | Negative | needs_client_input | p.545; BR-409-1 p.409; BR-409-2 p.409 | 1 | Authorization Only | [TD-TC-009305.step1.auth-only.json](test_data/TD-TC-009305.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009305.step2.completion.json](test_data/TD-TC-009305.step2.completion.json) |
| TC-009306 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then P | Single rule broken | Negative | needs_client_input | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009306.step1.auth-only.json](test_data/TD-TC-009306.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009306.step2.completion.json](test_data/TD-TC-009306.step2.completion.json) |
| TC-009307 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then C | Valid flow | Positive | needs_client_input | p.546; p.368; BR-85-10 p.85 | 1 | Authorization Only | [TD-TC-009307.step1.auth-only.json](test_data/TD-TC-009307.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009307.step2.cancellation.json](test_data/TD-TC-009307.step2.cancellation.json) |
| TC-009308 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then P | Valid flow | Positive | needs_client_input | p.545; BR-409-1 p.409; BR-368-2 p.368 | 1 | Authorization Only | [TD-TC-009308.step1.auth-only.json](test_data/TD-TC-009308.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009308.step2.completion.json](test_data/TD-TC-009308.step2.completion.json) |
| TC-009309 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then P | Valid flow | Positive | needs_client_input | p.545; p.545; p.546 | 1 | Authorization Only | [TD-TC-009309.step1.auth-only.json](test_data/TD-TC-009309.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009309.step2.completion.json](test_data/TD-TC-009309.step2.completion.json) |
|  |  |  |  |  | 3 | Purchase Reversal | [TD-TC-009309.step3.reversal.json](test_data/TD-TC-009309.step3.reversal.json) |
| TC-009310 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then P | Valid flow | Positive | needs_client_input | p.545; p.545; p.39 | 1 | Authorization Only | [TD-TC-009310.step1.auth-only.json](test_data/TD-TC-009310.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009310.step2.completion.json](test_data/TD-TC-009310.step2.completion.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009310.step3.timeout-reversal.json](test_data/TD-TC-009310.step3.timeout-reversal.json) |
| TC-009311 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then P | Valid flow | Positive | needs_client_input | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009311.step1.auth-only.json](test_data/TD-TC-009311.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009311.step2.completion.json](test_data/TD-TC-009311.step2.completion.json) |
| TC-009312 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then P | Valid flow | Positive | needs_client_input | p.545; p.511; p.83 | 1 | Authorization Only | [TD-TC-009312.step1.auth-only.json](test_data/TD-TC-009312.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009312.step2.completion.json](test_data/TD-TC-009312.step2.completion.json) |
| TC-009313 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then C | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Authorization Only | [TD-TC-009313.step1.auth-only.json](test_data/TD-TC-009313.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009313.step2.cancellation.json](test_data/TD-TC-009313.step2.cancellation.json) |
| TC-009314 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then A | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Authorization Only | [TD-TC-009314.step1.auth-only.json](test_data/TD-TC-009314.step1.auth-only.json) |
|  |  |  |  |  | 2 | Authorization Only | [TD-TC-009314.step2.split-tender.json](test_data/TD-TC-009314.step2.split-tender.json) |
| TC-009315 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then C | Invalid state transition | Negative | needs_client_input | p.546; p.511; p.83 | 1 | Authorization Only | [TD-TC-009315.step1.auth-only.json](test_data/TD-TC-009315.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009315.step2.cancellation.json](test_data/TD-TC-009315.step2.cancellation.json) |
|  |  |  |  |  | 3 | Cancellation | [TD-TC-009315.step3.cancellation.json](test_data/TD-TC-009315.step3.cancellation.json) |
| TC-009316 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then C | Time-based | Positive | requires_review | BR-85-2 p.85; p.511; p.83 | 1 | Authorization Only | [TD-TC-009316.step1.auth-only.json](test_data/TD-TC-009316.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009316.step2.cancellation.json](test_data/TD-TC-009316.step2.cancellation.json) |
| TC-009317 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then C | Running total / state | Positive | requires_review | p.546; p.368; BR-181-1 p.181 | 1 | Authorization Only | [TD-TC-009317.step1.auth-only.json](test_data/TD-TC-009317.step1.auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009317.step2.cancellation.json](test_data/TD-TC-009317.step2.cancellation.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009317.step3.totals.json](test_data/TD-TC-009317.step3.totals.json) |
| TC-009318 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then P | Running total / state | Positive | requires_review | p.545; BR-181-1 p.181; BR-183-1 p.183 | 1 | Authorization Only | [TD-TC-009318.step1.auth-only.json](test_data/TD-TC-009318.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009318.step2.completion.json](test_data/TD-TC-009318.step2.completion.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009318.step3.totals.json](test_data/TD-TC-009318.step3.totals.json) |
| TC-009319 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then T | Running total / state | Positive | requires_review | p.545; BR-181-1 p.181; BR-183-1 p.183 | 1 | Authorization Only | [TD-TC-009319.step1.auth-only.json](test_data/TD-TC-009319.step1.auth-only.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-009319.step2.totals.json](test_data/TD-TC-009319.step2.totals.json) |
| TC-009320 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then P | Response / oracle check | Negative | needs_client_input | p.545; BR-409-1 p.409; BR-368-2 p.368 | 1 | Authorization Only | [TD-TC-009320.step1.auth-only.json](test_data/TD-TC-009320.step1.auth-only.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009320.step2.completion.json](test_data/TD-TC-009320.step2.completion.json) |
| TC-009321 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only (card i | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009321.json](test_data/TD-TC-009321.json) |

### SC-ATL105-D552FDE1 - BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed @ Hospitality · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009544 BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Manual / Keyed Authorization Only  | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009544.json](test_data/TD-TC-009544.json) |
| TC-009545 BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Manual / Keyed Authorization Only  | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009545.json](test_data/TD-TC-009545.json) |

### SC-ATL105-37350FC3 - BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed @ Petroleum · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009581 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Manual / Keyed Authorization Only →  | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009581.json](test_data/TD-TC-009581.json) |
| TC-009582 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Manual / Keyed Authorization Only (c | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Authorization Only | [TD-TC-009582.json](test_data/TD-TC-009582.json) |

### SC-ATL105-41CAD4E4 - BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed @ Supermarket · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-D3D1E256 - BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed @ Utilities · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-2F941EC7 - BUYPASS ATL105 MasterCard Credit Balance Inquiry – Chip Fallback @ General Retail · attended POS
- Status: valid; context status: general; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009513 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Balance Inquiry → approved | Happy path | Positive | needs_client_input | p.546; p.511; p.83 | 1 | Balance Inquiry | [TD-TC-009513.json](test_data/TD-TC-009513.json) |
| TC-009514 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Balance Inquiry, then Total | Running total / state | Positive | requires_review | p.546; BR-181-1 p.181; BR-183-1 p.183 | 1 | Balance Inquiry | [TD-TC-009514.step1.balance-inquiry.json](test_data/TD-TC-009514.step1.balance-inquiry.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-009514.step2.totals.json](test_data/TD-TC-009514.step2.totals.json) |
| TC-009515 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Balance Inquiry (card issue | Response / oracle check | Negative | needs_client_input | p.546; p.511; p.83 | 1 | Balance Inquiry | [TD-TC-009515.json](test_data/TD-TC-009515.json) |

### SC-ATL105-49C2231B - BUYPASS ATL105 MasterCard Credit Balance Inquiry – Chip Fallback @ Supermarket · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-A6400475 - BUYPASS ATL105 MasterCard Credit Balance Inquiry – Chip Fallback @ Utilities · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-7645B626 - BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Magnetic Stripe @ General Retail · attended POS
- Status: valid; context status: general; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009507 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inqui | Happy path | Positive | needs_client_input | p.546; p.511; p.83 | 1 | Balance Inquiry | [TD-TC-009507.json](test_data/TD-TC-009507.json) |
| TC-009508 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inqui | Running total / state | Positive | requires_review | p.546; BR-181-1 p.181; BR-183-1 p.183 | 1 | Balance Inquiry | [TD-TC-009508.step1.balance-inquiry.json](test_data/TD-TC-009508.step1.balance-inquiry.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-009508.step2.totals.json](test_data/TD-TC-009508.step2.totals.json) |
| TC-009509 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inqui | Response / oracle check | Negative | needs_client_input | p.546; p.511; p.83 | 1 | Balance Inquiry | [TD-TC-009509.json](test_data/TD-TC-009509.json) |

### SC-ATL105-0E19698C - BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Magnetic Stripe @ Supermarket · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-FE53AF0A - BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Magnetic Stripe @ Utilities · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-09045E7A - BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Mobile Commerce Device @ General Retail · attended POS
- Status: unconfirmed; context status: general; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009519 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Balanc | Happy path | Positive | pending_sme | p.546; p.511; p.83 | 1 | Balance Inquiry | [TD-TC-009519.json](test_data/TD-TC-009519.json) |
| TC-009520 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Balanc | Running total / state | Positive | pending_sme | p.546; BR-181-1 p.181; BR-183-1 p.183 | 1 | Balance Inquiry | [TD-TC-009520.step1.balance-inquiry.json](test_data/TD-TC-009520.step1.balance-inquiry.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-009520.step2.totals.json](test_data/TD-TC-009520.step2.totals.json) |
| TC-009521 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Balanc | Response / oracle check | Negative | pending_sme | p.546; p.511; p.83 | 1 | Balance Inquiry | [TD-TC-009521.json](test_data/TD-TC-009521.json) |

### SC-ATL105-55D92531 - BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Mobile Commerce Device @ Supermarket · attended POS
- Status: unconfirmed; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-3DA9EEA4 - BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Mobile Commerce Device @ Utilities · attended POS
- Status: unconfirmed; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-A52A7906 - BUYPASS ATL105 MasterCard Credit Balance Inquiry – Credential on File @ Credential on File · customer present; card not present
- Status: unconfirmed; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009516 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Balance Inquiry → appr | Happy path | Positive | pending_sme | BR-83-1 p.83; p.511; p.83 | 1 | Balance Inquiry | [TD-TC-009516.json](test_data/TD-TC-009516.json) |
| TC-009517 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Balance Inquiry, then  | Running total / state | Positive | pending_sme | BR-181-1 p.181; BR-183-1 p.183; BR-235-7 p.235 | 1 | Balance Inquiry | [TD-TC-009517.step1.balance-inquiry.json](test_data/TD-TC-009517.step1.balance-inquiry.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-009517.step2.totals.json](test_data/TD-TC-009517.step2.totals.json) |
| TC-009518 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Balance Inquiry (card  | Response / oracle check | Negative | pending_sme | BR-83-1 p.83; p.511; p.83 | 1 | Balance Inquiry | [TD-TC-009518.json](test_data/TD-TC-009518.json) |

### SC-ATL105-491A7A04 - BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contact Chip @ General Retail · attended POS
- Status: valid; context status: general; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009496 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approv | Happy path | Positive | needs_client_input | p.546; p.511; p.83 | 1 | Balance Inquiry | [TD-TC-009496.json](test_data/TD-TC-009496.json) |
| TC-009497 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry, then To | Running total / state | Positive | requires_review | p.546; BR-181-1 p.181; BR-183-1 p.183 | 1 | Balance Inquiry | [TD-TC-009497.step1.balance-inquiry.json](test_data/TD-TC-009497.step1.balance-inquiry.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-009497.step2.totals.json](test_data/TD-TC-009497.step2.totals.json) |
| TC-009498 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry on a POS | Interaction (pairwise) | Positive | needs_client_input | p.546; p.511; p.83 | 1 | Balance Inquiry | [TD-TC-009498.json](test_data/TD-TC-009498.json) |
| TC-009499 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry (card is | Response / oracle check | Negative | needs_client_input | p.546; p.511; p.83 | 1 | Balance Inquiry | [TD-TC-009499.json](test_data/TD-TC-009499.json) |
| TC-009719 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry required | Single rule broken | Negative | ready | BR-162-2 p.162; BR-FISERV-EMV-GUIDE-74-7 p.74; BR-FISERV-EMV-GUIDE-87-6 p.87 | 1 |  | [TD-TC-009719.json](test_data/TD-TC-009719.json) |

### SC-ATL105-6E6D011E - BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contact Chip @ Supermarket · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-D8237178 - BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contact Chip @ Utilities · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-4030B66D - BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contactless Chip @ General Retail · attended POS
- Status: valid; context status: general; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009500 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry → ap | Happy path | Positive | needs_client_input | p.546; p.511; p.83 | 1 | Balance Inquiry | [TD-TC-009500.json](test_data/TD-TC-009500.json) |
| TC-009501 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry, the | Running total / state | Positive | requires_review | p.546; BR-181-1 p.181; BR-183-1 p.183 | 1 | Balance Inquiry | [TD-TC-009501.step1.balance-inquiry.json](test_data/TD-TC-009501.step1.balance-inquiry.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-009501.step2.totals.json](test_data/TD-TC-009501.step2.totals.json) |
| TC-009502 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry on a | Interaction (pairwise) | Positive | needs_client_input | p.546; p.511; p.83 | 1 | Balance Inquiry | [TD-TC-009502.json](test_data/TD-TC-009502.json) |
| TC-009503 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry (car | Response / oracle check | Negative | needs_client_input | p.546; p.511; p.83 | 1 | Balance Inquiry | [TD-TC-009503.json](test_data/TD-TC-009503.json) |

### SC-ATL105-D266ACC4 - BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contactless Chip @ Supermarket · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-C0BB3568 - BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contactless Chip @ Utilities · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-CF668DB7 - BUYPASS ATL105 MasterCard Credit Balance Inquiry – Magnetic Stripe @ General Retail · attended POS
- Status: spec_implied; context status: general; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009504 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approve | Happy path | Positive | needs_client_input | p.546; p.511; p.83 | 1 | Balance Inquiry | [TD-TC-009504.json](test_data/TD-TC-009504.json) |
| TC-009505 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Tot | Running total / state | Positive | requires_review | p.546; BR-181-1 p.181; BR-183-1 p.183 | 1 | Balance Inquiry | [TD-TC-009505.step1.balance-inquiry.json](test_data/TD-TC-009505.step1.balance-inquiry.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-009505.step2.totals.json](test_data/TD-TC-009505.step2.totals.json) |
| TC-009506 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Balance Inquiry (card iss | Response / oracle check | Negative | needs_client_input | p.546; p.511; p.83 | 1 | Balance Inquiry | [TD-TC-009506.json](test_data/TD-TC-009506.json) |

### SC-ATL105-9F0150D4 - BUYPASS ATL105 MasterCard Credit Balance Inquiry – Magnetic Stripe @ Supermarket · attended POS
- Status: spec_implied; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-D2243B65 - BUYPASS ATL105 MasterCard Credit Balance Inquiry – Magnetic Stripe @ Utilities · attended POS
- Status: spec_implied; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-AA20AEAE - BUYPASS ATL105 MasterCard Credit Balance Inquiry – Manual / Keyed @ General Retail · attended POS
- Status: valid; context status: general; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009510 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved | Happy path | Positive | needs_client_input | p.546; p.511; p.83 | 1 | Balance Inquiry | [TD-TC-009510.json](test_data/TD-TC-009510.json) |
| TC-009511 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Tota | Running total / state | Positive | requires_review | p.546; BR-181-1 p.181; BR-183-1 p.183 | 1 | Balance Inquiry | [TD-TC-009511.step1.balance-inquiry.json](test_data/TD-TC-009511.step1.balance-inquiry.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-009511.step2.totals.json](test_data/TD-TC-009511.step2.totals.json) |
| TC-009512 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issu | Response / oracle check | Negative | needs_client_input | p.546; p.511; p.83 | 1 | Balance Inquiry | [TD-TC-009512.json](test_data/TD-TC-009512.json) |

### SC-ATL105-AC0A2F97 - BUYPASS ATL105 MasterCard Credit Balance Inquiry – Manual / Keyed @ Supermarket · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-E696B3D1 - BUYPASS ATL105 MasterCard Credit Balance Inquiry – Manual / Keyed @ Utilities · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-3DF727E4 - BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Credential on File @ Mail Order · mail and/or telephone order
- Status: unconfirmed; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009414 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorizati | Happy path | Positive | pending_sme | p.546; BR-391-7 p.391; BR-403-4 p.403 | 1 | Mail/Phone Authorization Only | [TD-TC-009414.json](test_data/TD-TC-009414.json) |
| TC-009415 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorizati | Single rule broken | Negative | pending_sme | p.546; p.368; BR-85-10 p.85 | 1 | Mail/Phone Authorization Only | [TD-TC-009415.step1.moto-auth-only.json](test_data/TD-TC-009415.step1.moto-auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009415.step2.cancellation.json](test_data/TD-TC-009415.step2.cancellation.json) |
| TC-009416 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorizati | Single rule broken | Negative | pending_sme | p.546; p.368; p.511 | 1 | Mail/Phone Authorization Only | [TD-TC-009416.step1.moto-auth-only.json](test_data/TD-TC-009416.step1.moto-auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009416.step2.cancellation.json](test_data/TD-TC-009416.step2.cancellation.json) |
| TC-009417 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorizati | Single rule broken | Negative | pending_sme | p.545; BR-409-1 p.409; BR-409-2 p.409 | 1 | Mail/Phone Authorization Only | [TD-TC-009417.step1.moto-auth-only.json](test_data/TD-TC-009417.step1.moto-auth-only.json) |
|  |  |  |  |  | 2 | Mail/Phone Purchase | [TD-TC-009417.step2.completion.json](test_data/TD-TC-009417.step2.completion.json) |
| TC-009418 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorizati | Single rule broken | Negative | pending_sme | p.545; p.511; p.83 | 1 | Mail/Phone Authorization Only | [TD-TC-009418.step1.moto-auth-only.json](test_data/TD-TC-009418.step1.moto-auth-only.json) |
|  |  |  |  |  | 2 | Mail/Phone Purchase | [TD-TC-009418.step2.completion.json](test_data/TD-TC-009418.step2.completion.json) |
| TC-009419 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorizati | Valid flow | Positive | pending_sme | p.546; p.368; BR-85-10 p.85 | 1 | Mail/Phone Authorization Only | [TD-TC-009419.step1.moto-auth-only.json](test_data/TD-TC-009419.step1.moto-auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009419.step2.cancellation.json](test_data/TD-TC-009419.step2.cancellation.json) |
| TC-009420 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorizati | Valid flow | Positive | pending_sme | p.545; BR-409-1 p.409; BR-368-2 p.368 | 1 | Mail/Phone Authorization Only | [TD-TC-009420.step1.moto-auth-only.json](test_data/TD-TC-009420.step1.moto-auth-only.json) |
|  |  |  |  |  | 2 | Mail/Phone Purchase | [TD-TC-009420.step2.completion.json](test_data/TD-TC-009420.step2.completion.json) |
| TC-009421 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorizati | Invalid state transition | Negative | pending_sme | p.546; p.511; p.83 | 1 | Mail/Phone Authorization Only | [TD-TC-009421.step1.moto-auth-only.json](test_data/TD-TC-009421.step1.moto-auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009421.step2.cancellation.json](test_data/TD-TC-009421.step2.cancellation.json) |
|  |  |  |  |  | 3 | Cancellation | [TD-TC-009421.step3.cancellation.json](test_data/TD-TC-009421.step3.cancellation.json) |
| TC-009422 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorizati | Time-based | Positive | pending_sme | BR-85-3 p.85; p.511; p.83 | 1 | Mail/Phone Authorization Only | [TD-TC-009422.step1.moto-auth-only.json](test_data/TD-TC-009422.step1.moto-auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009422.step2.cancellation.json](test_data/TD-TC-009422.step2.cancellation.json) |
| TC-009423 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorizati | Running total / state | Positive | pending_sme | p.546; p.368; BR-181-1 p.181 | 1 | Mail/Phone Authorization Only | [TD-TC-009423.step1.moto-auth-only.json](test_data/TD-TC-009423.step1.moto-auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009423.step2.cancellation.json](test_data/TD-TC-009423.step2.cancellation.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009423.step3.totals.json](test_data/TD-TC-009423.step3.totals.json) |
| TC-009424 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorizati | Running total / state | Positive | pending_sme | p.545; BR-181-1 p.181; BR-183-1 p.183 | 1 | Mail/Phone Authorization Only | [TD-TC-009424.step1.moto-auth-only.json](test_data/TD-TC-009424.step1.moto-auth-only.json) |
|  |  |  |  |  | 2 | Mail/Phone Purchase | [TD-TC-009424.step2.completion.json](test_data/TD-TC-009424.step2.completion.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009424.step3.totals.json](test_data/TD-TC-009424.step3.totals.json) |
| TC-009425 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorizati | Running total / state | Positive | pending_sme | p.546; BR-181-1 p.181; BR-183-1 p.183 | 1 | Mail/Phone Authorization Only | [TD-TC-009425.step1.moto-auth-only.json](test_data/TD-TC-009425.step1.moto-auth-only.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-009425.step2.totals.json](test_data/TD-TC-009425.step2.totals.json) |
| TC-009426 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorizati | Response / oracle check | Negative | pending_sme | p.545; BR-409-1 p.409; BR-368-2 p.368 | 1 | Mail/Phone Authorization Only | [TD-TC-009426.step1.moto-auth-only.json](test_data/TD-TC-009426.step1.moto-auth-only.json) |
|  |  |  |  |  | 2 | Mail/Phone Purchase | [TD-TC-009426.step2.completion.json](test_data/TD-TC-009426.step2.completion.json) |
| TC-009427 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorizati | Response / oracle check | Negative | pending_sme | BR-83-1 p.83; BR-ATL105-TRANSARMOR-76-5 p.76; p.511 | 1 | Mail/Phone Authorization Only | [TD-TC-009427.json](test_data/TD-TC-009427.json) |

### SC-ATL105-12B03219 - BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Manual / Keyed @ Mail Order · mail and/or telephone order
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009385 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization O | Happy path | Positive | needs_client_input | p.546; BR-391-7 p.391; BR-403-4 p.403 | 1 | Mail/Phone Authorization Only | [TD-TC-009385.json](test_data/TD-TC-009385.json) |
| TC-009386 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization O | Single rule broken | Negative | needs_client_input | p.546; p.368; BR-85-10 p.85 | 1 | Mail/Phone Authorization Only | [TD-TC-009386.step1.moto-auth-only.json](test_data/TD-TC-009386.step1.moto-auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009386.step2.cancellation.json](test_data/TD-TC-009386.step2.cancellation.json) |
| TC-009387 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization O | Single rule broken | Negative | needs_client_input | p.546; p.368; p.511 | 1 | Mail/Phone Authorization Only | [TD-TC-009387.step1.moto-auth-only.json](test_data/TD-TC-009387.step1.moto-auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009387.step2.cancellation.json](test_data/TD-TC-009387.step2.cancellation.json) |
| TC-009388 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization O | Single rule broken | Negative | requires_review | p.545; BR-409-1 p.409; BR-409-2 p.409 | 1 | Mail/Phone Authorization Only | [TD-TC-009388.step1.moto-auth-only.json](test_data/TD-TC-009388.step1.moto-auth-only.json) |
|  |  |  |  |  | 2 | Mail/Phone Purchase | [TD-TC-009388.step2.completion.json](test_data/TD-TC-009388.step2.completion.json) |
| TC-009389 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization O | Single rule broken | Negative | requires_review | p.545; p.511; p.83 | 1 | Mail/Phone Authorization Only | [TD-TC-009389.step1.moto-auth-only.json](test_data/TD-TC-009389.step1.moto-auth-only.json) |
|  |  |  |  |  | 2 | Mail/Phone Purchase | [TD-TC-009389.step2.completion.json](test_data/TD-TC-009389.step2.completion.json) |
| TC-009390 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization O | Valid flow | Positive | needs_client_input | p.546; p.368; BR-85-10 p.85 | 1 | Mail/Phone Authorization Only | [TD-TC-009390.step1.moto-auth-only.json](test_data/TD-TC-009390.step1.moto-auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009390.step2.cancellation.json](test_data/TD-TC-009390.step2.cancellation.json) |
| TC-009391 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization O | Valid flow | Positive | requires_review | p.545; BR-409-1 p.409; BR-368-2 p.368 | 1 | Mail/Phone Authorization Only | [TD-TC-009391.step1.moto-auth-only.json](test_data/TD-TC-009391.step1.moto-auth-only.json) |
|  |  |  |  |  | 2 | Mail/Phone Purchase | [TD-TC-009391.step2.completion.json](test_data/TD-TC-009391.step2.completion.json) |
| TC-009392 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization O | Invalid state transition | Negative | needs_client_input | p.546; p.511; p.83 | 1 | Mail/Phone Authorization Only | [TD-TC-009392.step1.moto-auth-only.json](test_data/TD-TC-009392.step1.moto-auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009392.step2.cancellation.json](test_data/TD-TC-009392.step2.cancellation.json) |
|  |  |  |  |  | 3 | Cancellation | [TD-TC-009392.step3.cancellation.json](test_data/TD-TC-009392.step3.cancellation.json) |
| TC-009393 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization O | Time-based | Positive | requires_review | BR-85-2 p.85; p.511; p.83 | 1 | Mail/Phone Authorization Only | [TD-TC-009393.step1.moto-auth-only.json](test_data/TD-TC-009393.step1.moto-auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009393.step2.cancellation.json](test_data/TD-TC-009393.step2.cancellation.json) |
| TC-009394 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization O | Running total / state | Positive | requires_review | p.546; p.368; BR-181-1 p.181 | 1 | Mail/Phone Authorization Only | [TD-TC-009394.step1.moto-auth-only.json](test_data/TD-TC-009394.step1.moto-auth-only.json) |
|  |  |  |  |  | 2 | Cancellation | [TD-TC-009394.step2.cancellation.json](test_data/TD-TC-009394.step2.cancellation.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009394.step3.totals.json](test_data/TD-TC-009394.step3.totals.json) |
| TC-009395 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization O | Running total / state | Positive | requires_review | p.545; BR-181-1 p.181; BR-183-1 p.183 | 1 | Mail/Phone Authorization Only | [TD-TC-009395.step1.moto-auth-only.json](test_data/TD-TC-009395.step1.moto-auth-only.json) |
|  |  |  |  |  | 2 | Mail/Phone Purchase | [TD-TC-009395.step2.completion.json](test_data/TD-TC-009395.step2.completion.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009395.step3.totals.json](test_data/TD-TC-009395.step3.totals.json) |
| TC-009396 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization O | Running total / state | Positive | requires_review | p.546; BR-181-1 p.181; BR-183-1 p.183 | 1 | Mail/Phone Authorization Only | [TD-TC-009396.step1.moto-auth-only.json](test_data/TD-TC-009396.step1.moto-auth-only.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-009396.step2.totals.json](test_data/TD-TC-009396.step2.totals.json) |
| TC-009397 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization O | Response / oracle check | Negative | needs_client_input | p.545; BR-409-1 p.409; BR-368-2 p.368 | 1 | Mail/Phone Authorization Only | [TD-TC-009397.step1.moto-auth-only.json](test_data/TD-TC-009397.step1.moto-auth-only.json) |
|  |  |  |  |  | 2 | Mail/Phone Purchase | [TD-TC-009397.step2.completion.json](test_data/TD-TC-009397.step2.completion.json) |
| TC-009398 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization O | Response / oracle check | Negative | needs_client_input | p.546; BR-391-7 p.391; BR-403-4 p.403 | 1 | Mail/Phone Authorization Only | [TD-TC-009398.json](test_data/TD-TC-009398.json) |
| TC-009399 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization O | Issuer outcome | Positive | needs_client_input | BR-240-1 p.240; BR-252-3 p.252; BR-266-3 p.266 | 1 | Mail/Phone Authorization Only | [TD-TC-009399.json](test_data/TD-TC-009399.json) |
| TC-009400 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization O | Issuer outcome | Positive | needs_client_input | BR-240-1 p.240; BR-252-3 p.252; BR-266-3 p.266 | 1 | Mail/Phone Authorization Only | [TD-TC-009400.json](test_data/TD-TC-009400.json) |
| TC-009401 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization O | Issuer outcome | Positive | needs_client_input | BR-240-1 p.240; BR-252-3 p.252; BR-266-3 p.266 | 1 | Mail/Phone Authorization Only | [TD-TC-009401.json](test_data/TD-TC-009401.json) |
| TC-009402 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization O | Issuer outcome | Positive | needs_client_input | BR-240-1 p.240; BR-252-3 p.252; BR-266-3 p.266 | 1 | Mail/Phone Authorization Only | [TD-TC-009402.json](test_data/TD-TC-009402.json) |
| TC-009403 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization O | Issuer outcome | Positive | needs_client_input | BR-240-1 p.240; BR-252-3 p.252; BR-266-3 p.266 | 1 | Mail/Phone Authorization Only | [TD-TC-009403.json](test_data/TD-TC-009403.json) |
| TC-009404 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization O | Issuer outcome | Positive | needs_client_input | BR-240-1 p.240; BR-252-3 p.252; BR-266-3 p.266 | 1 | Mail/Phone Authorization Only | [TD-TC-009404.json](test_data/TD-TC-009404.json) |
| TC-009405 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization O | Issuer outcome | Positive | needs_client_input | BR-240-1 p.240; BR-252-3 p.252; BR-266-3 p.266 | 1 | Mail/Phone Authorization Only | [TD-TC-009405.json](test_data/TD-TC-009405.json) |
| TC-009406 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization O | Issuer outcome | Positive | needs_client_input | BR-240-1 p.240; BR-252-3 p.252; BR-266-3 p.266 | 1 | Mail/Phone Authorization Only | [TD-TC-009406.json](test_data/TD-TC-009406.json) |
| TC-009407 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization O | Issuer outcome | Positive | needs_client_input | BR-240-1 p.240; BR-252-3 p.252; BR-266-3 p.266 | 1 | Mail/Phone Authorization Only | [TD-TC-009407.json](test_data/TD-TC-009407.json) |
| TC-009408 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization O | Single rule broken | Negative | needs_client_input | p.511; p.83; p.81 | 1 | Mail/Phone Authorization Only | [TD-TC-009408.json](test_data/TD-TC-009408.json) |
| TC-009409 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization O | Single rule broken | Negative | needs_client_input | p.511; p.83; p.81 | 1 | Mail/Phone Authorization Only | [TD-TC-009409.json](test_data/TD-TC-009409.json) |
| TC-009410 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization O | Single rule broken | Negative | needs_client_input | p.695; p.511; p.83 | 1 | Mail/Phone Authorization Only | [TD-TC-009410.json](test_data/TD-TC-009410.json) |
| TC-009411 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization O | Single rule broken | Negative | needs_client_input | p.695; p.511; p.83 | 1 | Mail/Phone Authorization Only | [TD-TC-009411.json](test_data/TD-TC-009411.json) |
| TC-009412 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization O | Single rule broken | Negative | needs_client_input | p.695; p.511; p.83 | 1 | Mail/Phone Authorization Only | [TD-TC-009412.json](test_data/TD-TC-009412.json) |
| TC-009413 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization O | Single rule broken | Negative | needs_client_input | p.695; p.511; p.83 | 1 | Mail/Phone Authorization Only | [TD-TC-009413.json](test_data/TD-TC-009413.json) |

### SC-ATL105-D2FEACFC - BUYPASS ATL105 MasterCard Credit Mail/Phone Purchase – Credential on File @ Mail Order · mail and/or telephone order
- Status: unconfirmed; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009193 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase →  | Happy path | Positive | pending_sme | BR-83-1 p.83; p.511; p.83 | 1 | Mail/Phone Purchase | [TD-TC-009193.json](test_data/TD-TC-009193.json) |
| TC-009194 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, t | Single rule broken | Negative | pending_sme | p.546; p.546; BR-84-9 p.84 | 1 | Mail/Phone Purchase | [TD-TC-009194.step1.moto-purchase.json](test_data/TD-TC-009194.step1.moto-purchase.json) |
|  |  |  |  |  | 2 | Mail/Phone Reversal | [TD-TC-009194.step2.moto-reversal.json](test_data/TD-TC-009194.step2.moto-reversal.json) |
| TC-009195 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, t | Single rule broken | Negative | pending_sme | p.546; p.546; p.511 | 1 | Mail/Phone Purchase | [TD-TC-009195.step1.moto-purchase.json](test_data/TD-TC-009195.step1.moto-purchase.json) |
|  |  |  |  |  | 2 | Mail/Phone Reversal | [TD-TC-009195.step2.moto-reversal.json](test_data/TD-TC-009195.step2.moto-reversal.json) |
| TC-009196 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase (n | Single rule broken | Negative | pending_sme | p.546; p.39; p.40 | 1 | Mail/Phone Purchase | [TD-TC-009196.step1.moto-purchase.json](test_data/TD-TC-009196.step1.moto-purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009196.step2.timeout-reversal.json](test_data/TD-TC-009196.step2.timeout-reversal.json) |
| TC-009197 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase (n | Single rule broken | Negative | pending_sme | p.546; p.39; p.40 | 1 | Mail/Phone Purchase | [TD-TC-009197.step1.moto-purchase.json](test_data/TD-TC-009197.step1.moto-purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009197.step2.timeout-reversal.json](test_data/TD-TC-009197.step2.timeout-reversal.json) |
| TC-009198 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase wi | Decision table | Positive | pending_sme | BR-40-4 p.40; BR-40-13 p.40; BR-44-1 p.44 | 1 | Mail/Phone Purchase | [TD-TC-009198.json](test_data/TD-TC-009198.json) |
| TC-009199 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, t | Valid flow | Positive | pending_sme | p.546; p.546; BR-84-9 p.84 | 1 | Mail/Phone Purchase | [TD-TC-009199.step1.moto-purchase.json](test_data/TD-TC-009199.step1.moto-purchase.json) |
|  |  |  |  |  | 2 | Mail/Phone Reversal | [TD-TC-009199.step2.moto-reversal.json](test_data/TD-TC-009199.step2.moto-reversal.json) |
| TC-009200 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase (n | Valid flow | Positive | pending_sme | p.546; p.39; BR-40-9 p.40 | 1 | Mail/Phone Purchase | [TD-TC-009200.step1.moto-purchase.json](test_data/TD-TC-009200.step1.moto-purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009200.step2.timeout-reversal.json](test_data/TD-TC-009200.step2.timeout-reversal.json) |
| TC-009201 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, t | Invalid state transition | Negative | pending_sme | p.546; BR-403-4 p.403; p.511 | 1 | Mail/Phone Purchase | [TD-TC-009201.step1.moto-purchase.json](test_data/TD-TC-009201.step1.moto-purchase.json) |
|  |  |  |  |  | 2 | Mail/Phone Reversal | [TD-TC-009201.step2.moto-reversal.json](test_data/TD-TC-009201.step2.moto-reversal.json) |
|  |  |  |  |  | 3 | Mail/Phone Reversal | [TD-TC-009201.step3.moto-reversal.json](test_data/TD-TC-009201.step3.moto-reversal.json) |
| TC-009202 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase (n | Invalid state transition | Negative | pending_sme | p.546; BR-40-13 p.40; BR-39-1 p.39 | 1 | Mail/Phone Purchase | [TD-TC-009202.step1.moto-purchase.json](test_data/TD-TC-009202.step1.moto-purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009202.step2.timeout-reversal.json](test_data/TD-TC-009202.step2.timeout-reversal.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009202.step3.timeout-reversal.json](test_data/TD-TC-009202.step3.timeout-reversal.json) |
| TC-009203 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase (n | Fault / recovery | Positive | pending_sme | BR-39-1 p.39; p.511; p.83 | 1 | Mail/Phone Purchase | [TD-TC-009203.step1.moto-purchase.json](test_data/TD-TC-009203.step1.moto-purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009203.step2.timeout-reversal.json](test_data/TD-TC-009203.step2.timeout-reversal.json) |
| TC-009204 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, t | Running total / state | Positive | pending_sme | p.546; p.546; BR-181-1 p.181 | 1 | Mail/Phone Purchase | [TD-TC-009204.step1.moto-purchase.json](test_data/TD-TC-009204.step1.moto-purchase.json) |
|  |  |  |  |  | 2 | Mail/Phone Reversal | [TD-TC-009204.step2.moto-reversal.json](test_data/TD-TC-009204.step2.moto-reversal.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009204.step3.totals.json](test_data/TD-TC-009204.step3.totals.json) |
| TC-009205 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, t | Running total / state | Positive | pending_sme | p.545; BR-181-1 p.181; BR-183-1 p.183 | 1 | Mail/Phone Purchase | [TD-TC-009205.step1.moto-purchase.json](test_data/TD-TC-009205.step1.moto-purchase.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-009205.step2.totals.json](test_data/TD-TC-009205.step2.totals.json) |
| TC-009206 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase (c | Response / oracle check | Negative | pending_sme | p.545; BR-391-7 p.391; BR-403-4 p.403 | 1 | Mail/Phone Purchase | [TD-TC-009206.json](test_data/TD-TC-009206.json) |

### SC-ATL105-6BE2183C - BUYPASS ATL105 MasterCard Credit Mail/Phone Purchase – Manual / Keyed @ Mail Order · mail and/or telephone order
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009177 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then  | Happy path | Positive | needs_client_input | p.511; p.83; p.81 | 1 | Mail/Phone Purchase | [TD-TC-009177.step1.moto-purchase.json](test_data/TD-TC-009177.step1.moto-purchase.json) |
|  |  |  |  |  | 2 | Mail/Phone Reversal | [TD-TC-009177.step2.moto-reversal.json](test_data/TD-TC-009177.step2.moto-reversal.json) |
| TC-009178 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then  | Happy path | Positive | needs_client_input | p.567; p.511; p.83 | 1 | Mail/Phone Purchase | [TD-TC-009178.step1.moto-purchase.json](test_data/TD-TC-009178.step1.moto-purchase.json) |
|  |  |  |  |  | 2 | Mail/Phone Reversal | [TD-TC-009178.step2.moto-reversal.json](test_data/TD-TC-009178.step2.moto-reversal.json) |
| TC-009179 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase → appr | Happy path | Positive | needs_client_input | p.545; BR-391-7 p.391; BR-403-4 p.403 | 1 | Mail/Phone Purchase | [TD-TC-009179.json](test_data/TD-TC-009179.json) |
| TC-009180 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then  | Single rule broken | Negative | needs_client_input | p.546; p.546; BR-84-9 p.84 | 1 | Mail/Phone Purchase | [TD-TC-009180.step1.moto-purchase.json](test_data/TD-TC-009180.step1.moto-purchase.json) |
|  |  |  |  |  | 2 | Mail/Phone Reversal | [TD-TC-009180.step2.moto-reversal.json](test_data/TD-TC-009180.step2.moto-reversal.json) |
| TC-009181 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then  | Single rule broken | Negative | needs_client_input | p.546; p.546; p.511 | 1 | Mail/Phone Purchase | [TD-TC-009181.step1.moto-purchase.json](test_data/TD-TC-009181.step1.moto-purchase.json) |
|  |  |  |  |  | 2 | Mail/Phone Reversal | [TD-TC-009181.step2.moto-reversal.json](test_data/TD-TC-009181.step2.moto-reversal.json) |
| TC-009182 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no re | Single rule broken | Negative | needs_client_input | p.546; p.39; p.40 | 1 | Mail/Phone Purchase | [TD-TC-009182.step1.moto-purchase.json](test_data/TD-TC-009182.step1.moto-purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009182.step2.timeout-reversal.json](test_data/TD-TC-009182.step2.timeout-reversal.json) |
| TC-009183 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no re | Single rule broken | Negative | needs_client_input | p.546; p.39; p.40 | 1 | Mail/Phone Purchase | [TD-TC-009183.step1.moto-purchase.json](test_data/TD-TC-009183.step1.moto-purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009183.step2.timeout-reversal.json](test_data/TD-TC-009183.step2.timeout-reversal.json) |
| TC-009184 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase with i | Decision table | Positive | needs_client_input | BR-40-4 p.40; BR-40-13 p.40; BR-44-1 p.44 | 1 | Mail/Phone Purchase | [TD-TC-009184.json](test_data/TD-TC-009184.json) |
| TC-009185 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then  | Valid flow | Positive | needs_client_input | p.546; p.546; BR-84-9 p.84 | 1 | Mail/Phone Purchase | [TD-TC-009185.step1.moto-purchase.json](test_data/TD-TC-009185.step1.moto-purchase.json) |
|  |  |  |  |  | 2 | Mail/Phone Reversal | [TD-TC-009185.step2.moto-reversal.json](test_data/TD-TC-009185.step2.moto-reversal.json) |
| TC-009186 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no re | Valid flow | Positive | needs_client_input | p.546; p.39; BR-40-9 p.40 | 1 | Mail/Phone Purchase | [TD-TC-009186.step1.moto-purchase.json](test_data/TD-TC-009186.step1.moto-purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009186.step2.timeout-reversal.json](test_data/TD-TC-009186.step2.timeout-reversal.json) |
| TC-009187 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then  | Invalid state transition | Negative | needs_client_input | p.546; BR-403-4 p.403; p.511 | 1 | Mail/Phone Purchase | [TD-TC-009187.step1.moto-purchase.json](test_data/TD-TC-009187.step1.moto-purchase.json) |
|  |  |  |  |  | 2 | Mail/Phone Reversal | [TD-TC-009187.step2.moto-reversal.json](test_data/TD-TC-009187.step2.moto-reversal.json) |
|  |  |  |  |  | 3 | Mail/Phone Reversal | [TD-TC-009187.step3.moto-reversal.json](test_data/TD-TC-009187.step3.moto-reversal.json) |
| TC-009188 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no re | Invalid state transition | Negative | needs_client_input | p.546; BR-40-13 p.40; BR-39-1 p.39 | 1 | Mail/Phone Purchase | [TD-TC-009188.step1.moto-purchase.json](test_data/TD-TC-009188.step1.moto-purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009188.step2.timeout-reversal.json](test_data/TD-TC-009188.step2.timeout-reversal.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009188.step3.timeout-reversal.json](test_data/TD-TC-009188.step3.timeout-reversal.json) |
| TC-009189 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no re | Fault / recovery | Positive | needs_client_input | BR-39-1 p.39; p.511; p.83 | 1 | Mail/Phone Purchase | [TD-TC-009189.step1.moto-purchase.json](test_data/TD-TC-009189.step1.moto-purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009189.step2.timeout-reversal.json](test_data/TD-TC-009189.step2.timeout-reversal.json) |
| TC-009190 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then  | Running total / state | Positive | requires_review | p.546; p.546; BR-181-1 p.181 | 1 | Mail/Phone Purchase | [TD-TC-009190.step1.moto-purchase.json](test_data/TD-TC-009190.step1.moto-purchase.json) |
|  |  |  |  |  | 2 | Mail/Phone Reversal | [TD-TC-009190.step2.moto-reversal.json](test_data/TD-TC-009190.step2.moto-reversal.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009190.step3.totals.json](test_data/TD-TC-009190.step3.totals.json) |
| TC-009191 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then  | Running total / state | Positive | requires_review | p.545; BR-181-1 p.181; BR-183-1 p.183 | 1 | Mail/Phone Purchase | [TD-TC-009191.step1.moto-purchase.json](test_data/TD-TC-009191.step1.moto-purchase.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-009191.step2.totals.json](test_data/TD-TC-009191.step2.totals.json) |
| TC-009192 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (card  | Response / oracle check | Negative | needs_client_input | p.545; BR-391-7 p.391; BR-403-4 p.403 | 1 | Mail/Phone Purchase | [TD-TC-009192.json](test_data/TD-TC-009192.json) |
| TC-009717 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase Requir | Single rule broken | Negative | needs_client_input | BR-89-3 p.89; BR-89-5 p.89; BR-89-10 p.89 | 1 |  | [TD-TC-009717.json](test_data/TD-TC-009717.json) |

### SC-ATL105-873CDFFE - BUYPASS ATL105 MasterCard Credit Merchandise Return – Chip Fallback @ General Retail · attended POS
- Status: valid; context status: general; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009472 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Merchandise Return → approv | Happy path | Positive | needs_client_input | p.546; BR-ATL105-TRANSARMOR-21-1 p.21; p.511 | 1 | Merchandise Return | [TD-TC-009472.json](test_data/TD-TC-009472.json) |
| TC-009473 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Merchandise Return, then Vo | Single rule broken | Negative | needs_client_input | p.546; p.546; p.84 | 1 | Merchandise Return | [TD-TC-009473.step1.return.json](test_data/TD-TC-009473.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009473.step2.void-return.json](test_data/TD-TC-009473.step2.void-return.json) |
| TC-009474 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Merchandise Return, then Vo | Single rule broken | Negative | needs_client_input | p.546; p.546; p.511 | 1 | Merchandise Return | [TD-TC-009474.step1.return.json](test_data/TD-TC-009474.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009474.step2.void-return.json](test_data/TD-TC-009474.step2.void-return.json) |
| TC-009475 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Merchandise Return, then Vo | Valid flow | Positive | needs_client_input | p.546; p.546; BR-84-9 p.84 | 1 | Merchandise Return | [TD-TC-009475.step1.return.json](test_data/TD-TC-009475.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009475.step2.void-return.json](test_data/TD-TC-009475.step2.void-return.json) |
| TC-009476 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Merchandise Return, then Vo | Invalid state transition | Negative | needs_client_input | p.546; p.511; p.83 | 1 | Merchandise Return | [TD-TC-009476.step1.return.json](test_data/TD-TC-009476.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009476.step2.void-return.json](test_data/TD-TC-009476.step2.void-return.json) |
|  |  |  |  |  | 3 | Void of a Merchandise Return | [TD-TC-009476.step3.void-return.json](test_data/TD-TC-009476.step3.void-return.json) |
| TC-009477 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Merchandise Return, then Vo | Running total / state | Positive | requires_review | p.546; p.546; BR-181-1 p.181 | 1 | Merchandise Return | [TD-TC-009477.step1.return.json](test_data/TD-TC-009477.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009477.step2.void-return.json](test_data/TD-TC-009477.step2.void-return.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009477.step3.totals.json](test_data/TD-TC-009477.step3.totals.json) |
| TC-009478 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Merchandise Return, then To | Running total / state | Positive | requires_review | p.546; BR-181-1 p.181; BR-183-1 p.183 | 1 | Merchandise Return | [TD-TC-009478.step1.return.json](test_data/TD-TC-009478.step1.return.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-009478.step2.totals.json](test_data/TD-TC-009478.step2.totals.json) |
| TC-009479 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Merchandise Return (card is | Response / oracle check | Negative | needs_client_input | p.546; BR-ATL105-TRANSARMOR-21-1 p.21; p.511 | 1 | Merchandise Return | [TD-TC-009479.json](test_data/TD-TC-009479.json) |

### SC-ATL105-4B839359 - BUYPASS ATL105 MasterCard Credit Merchandise Return – Chip Fallback @ Petroleum · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009592 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Chip Fallback Merchandise Return → a | Happy path | Positive | needs_client_input | p.546; BR-ATL105-TRANSARMOR-21-1 p.21; p.511 | 1 | Merchandise Return | [TD-TC-009592.json](test_data/TD-TC-009592.json) |

### SC-ATL105-C4EB18DF - BUYPASS ATL105 MasterCard Credit Merchandise Return – Chip Fallback @ Supermarket · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-801B9EC9 - BUYPASS ATL105 MasterCard Credit Merchandise Return – Chip Fallback @ Utilities · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-FE1C30BA - BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Magnetic Stripe @ General Retail · attended POS
- Status: valid; context status: general; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009454 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise R | Happy path | Positive | needs_client_input | p.511; p.83; p.86 | 1 | Merchandise Return | [TD-TC-009454.step1.return.json](test_data/TD-TC-009454.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009454.step2.void-return.json](test_data/TD-TC-009454.step2.void-return.json) |
| TC-009455 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise R | Happy path | Positive | needs_client_input | p.567; p.511; p.83 | 1 | Merchandise Return | [TD-TC-009455.step1.return.json](test_data/TD-TC-009455.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009455.step2.void-return.json](test_data/TD-TC-009455.step2.void-return.json) |
| TC-009456 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise R | Happy path | Positive | needs_client_input | p.546; BR-ATL105-TRANSARMOR-21-1 p.21; p.511 | 1 | Merchandise Return | [TD-TC-009456.json](test_data/TD-TC-009456.json) |
| TC-009457 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise R | Single rule broken | Negative | needs_client_input | p.546; p.546; p.84 | 1 | Merchandise Return | [TD-TC-009457.step1.return.json](test_data/TD-TC-009457.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009457.step2.void-return.json](test_data/TD-TC-009457.step2.void-return.json) |
| TC-009458 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise R | Single rule broken | Negative | needs_client_input | p.546; p.546; p.511 | 1 | Merchandise Return | [TD-TC-009458.step1.return.json](test_data/TD-TC-009458.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009458.step2.void-return.json](test_data/TD-TC-009458.step2.void-return.json) |
| TC-009459 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise R | Valid flow | Positive | needs_client_input | p.546; p.546; BR-84-9 p.84 | 1 | Merchandise Return | [TD-TC-009459.step1.return.json](test_data/TD-TC-009459.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009459.step2.void-return.json](test_data/TD-TC-009459.step2.void-return.json) |
| TC-009460 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise R | Invalid state transition | Negative | needs_client_input | p.546; p.511; p.83 | 1 | Merchandise Return | [TD-TC-009460.step1.return.json](test_data/TD-TC-009460.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009460.step2.void-return.json](test_data/TD-TC-009460.step2.void-return.json) |
|  |  |  |  |  | 3 | Void of a Merchandise Return | [TD-TC-009460.step3.void-return.json](test_data/TD-TC-009460.step3.void-return.json) |
| TC-009461 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise R | Running total / state | Positive | requires_review | p.546; p.546; BR-181-1 p.181 | 1 | Merchandise Return | [TD-TC-009461.step1.return.json](test_data/TD-TC-009461.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009461.step2.void-return.json](test_data/TD-TC-009461.step2.void-return.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009461.step3.totals.json](test_data/TD-TC-009461.step3.totals.json) |
| TC-009462 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise R | Running total / state | Positive | requires_review | p.546; BR-181-1 p.181; BR-183-1 p.183 | 1 | Merchandise Return | [TD-TC-009462.step1.return.json](test_data/TD-TC-009462.step1.return.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-009462.step2.totals.json](test_data/TD-TC-009462.step2.totals.json) |
| TC-009463 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise R | Response / oracle check | Negative | needs_client_input | p.546; BR-ATL105-TRANSARMOR-21-1 p.21; p.511 | 1 | Merchandise Return | [TD-TC-009463.json](test_data/TD-TC-009463.json) |

### SC-ATL105-D2A34953 - BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Magnetic Stripe @ Petroleum · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009590 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Contactless Magnetic Stripe Merchand | Happy path | Positive | needs_client_input | p.546; BR-ATL105-TRANSARMOR-21-1 p.21; p.511 | 1 | Merchandise Return | [TD-TC-009590.json](test_data/TD-TC-009590.json) |

### SC-ATL105-AC2FB54A - BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Magnetic Stripe @ Supermarket · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-9D86DA57 - BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Magnetic Stripe @ Utilities · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-DA3E80BE - BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Mobile Commerce Device @ General Retail · attended POS
- Status: unconfirmed; context status: general; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009488 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Mercha | Happy path | Positive | pending_sme | p.546; BR-ATL105-TRANSARMOR-21-1 p.21; p.511 | 1 | Merchandise Return | [TD-TC-009488.json](test_data/TD-TC-009488.json) |
| TC-009489 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Mercha | Single rule broken | Negative | pending_sme | p.546; p.546; p.84 | 1 | Merchandise Return | [TD-TC-009489.step1.return.json](test_data/TD-TC-009489.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009489.step2.void-return.json](test_data/TD-TC-009489.step2.void-return.json) |
| TC-009490 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Mercha | Single rule broken | Negative | pending_sme | p.546; p.546; p.511 | 1 | Merchandise Return | [TD-TC-009490.step1.return.json](test_data/TD-TC-009490.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009490.step2.void-return.json](test_data/TD-TC-009490.step2.void-return.json) |
| TC-009491 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Mercha | Valid flow | Positive | pending_sme | p.546; p.546; BR-84-9 p.84 | 1 | Merchandise Return | [TD-TC-009491.step1.return.json](test_data/TD-TC-009491.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009491.step2.void-return.json](test_data/TD-TC-009491.step2.void-return.json) |
| TC-009492 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Mercha | Invalid state transition | Negative | pending_sme | p.546; p.511; p.83 | 1 | Merchandise Return | [TD-TC-009492.step1.return.json](test_data/TD-TC-009492.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009492.step2.void-return.json](test_data/TD-TC-009492.step2.void-return.json) |
|  |  |  |  |  | 3 | Void of a Merchandise Return | [TD-TC-009492.step3.void-return.json](test_data/TD-TC-009492.step3.void-return.json) |
| TC-009493 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Mercha | Running total / state | Positive | pending_sme | p.546; p.546; BR-181-1 p.181 | 1 | Merchandise Return | [TD-TC-009493.step1.return.json](test_data/TD-TC-009493.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009493.step2.void-return.json](test_data/TD-TC-009493.step2.void-return.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009493.step3.totals.json](test_data/TD-TC-009493.step3.totals.json) |
| TC-009494 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Mercha | Running total / state | Positive | pending_sme | p.546; BR-181-1 p.181; BR-183-1 p.183 | 1 | Merchandise Return | [TD-TC-009494.step1.return.json](test_data/TD-TC-009494.step1.return.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-009494.step2.totals.json](test_data/TD-TC-009494.step2.totals.json) |
| TC-009495 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Mercha | Response / oracle check | Negative | pending_sme | p.546; BR-ATL105-TRANSARMOR-21-1 p.21; p.511 | 1 | Merchandise Return | [TD-TC-009495.json](test_data/TD-TC-009495.json) |

### SC-ATL105-7E0F33A6 - BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Mobile Commerce Device @ Petroleum · attended POS
- Status: unconfirmed; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009593 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Contactless Mobile Commerce Device M | Happy path | Positive | pending_sme | p.546; BR-ATL105-TRANSARMOR-21-1 p.21; p.511 | 1 | Merchandise Return | [TD-TC-009593.json](test_data/TD-TC-009593.json) |

### SC-ATL105-D18425E7 - BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Mobile Commerce Device @ Supermarket · attended POS
- Status: unconfirmed; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-30E7E142 - BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Mobile Commerce Device @ Utilities · attended POS
- Status: unconfirmed; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-9E4464F0 - BUYPASS ATL105 MasterCard Credit Merchandise Return – Credential on File @ Credential on File · customer present; card not present
- Status: unconfirmed; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009480 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Merchandise Return → a | Happy path | Positive | pending_sme | p.546; BR-ATL105-TRANSARMOR-21-1 p.21; p.511 | 1 | Merchandise Return | [TD-TC-009480.json](test_data/TD-TC-009480.json) |
| TC-009481 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Merchandise Return, th | Single rule broken | Negative | pending_sme | p.546; p.546; p.84 | 1 | Merchandise Return | [TD-TC-009481.step1.return.json](test_data/TD-TC-009481.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009481.step2.void-return.json](test_data/TD-TC-009481.step2.void-return.json) |
| TC-009482 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Merchandise Return, th | Single rule broken | Negative | pending_sme | p.546; p.546; p.511 | 1 | Merchandise Return | [TD-TC-009482.step1.return.json](test_data/TD-TC-009482.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009482.step2.void-return.json](test_data/TD-TC-009482.step2.void-return.json) |
| TC-009483 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Merchandise Return, th | Valid flow | Positive | pending_sme | p.546; p.546; BR-84-9 p.84 | 1 | Merchandise Return | [TD-TC-009483.step1.return.json](test_data/TD-TC-009483.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009483.step2.void-return.json](test_data/TD-TC-009483.step2.void-return.json) |
| TC-009484 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Merchandise Return, th | Invalid state transition | Negative | pending_sme | p.546; p.511; p.83 | 1 | Merchandise Return | [TD-TC-009484.step1.return.json](test_data/TD-TC-009484.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009484.step2.void-return.json](test_data/TD-TC-009484.step2.void-return.json) |
|  |  |  |  |  | 3 | Void of a Merchandise Return | [TD-TC-009484.step3.void-return.json](test_data/TD-TC-009484.step3.void-return.json) |
| TC-009485 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Merchandise Return, th | Running total / state | Positive | pending_sme | p.546; p.546; BR-181-1 p.181 | 1 | Merchandise Return | [TD-TC-009485.step1.return.json](test_data/TD-TC-009485.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009485.step2.void-return.json](test_data/TD-TC-009485.step2.void-return.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009485.step3.totals.json](test_data/TD-TC-009485.step3.totals.json) |
| TC-009486 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Merchandise Return, th | Running total / state | Positive | pending_sme | p.546; BR-181-1 p.181; BR-183-1 p.183 | 1 | Merchandise Return | [TD-TC-009486.step1.return.json](test_data/TD-TC-009486.step1.return.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-009486.step2.totals.json](test_data/TD-TC-009486.step2.totals.json) |
| TC-009487 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Merchandise Return (ca | Response / oracle check | Negative | pending_sme | p.546; BR-ATL105-TRANSARMOR-21-1 p.21; p.511 | 1 | Merchandise Return | [TD-TC-009487.json](test_data/TD-TC-009487.json) |

### SC-ATL105-09CE3848 - BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contact Chip @ General Retail · attended POS
- Status: valid; context status: general; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009428 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return → app | Happy path | Positive | needs_client_input | p.546; BR-ATL105-TRANSARMOR-21-1 p.21; p.511 | 1 | Merchandise Return | [TD-TC-009428.json](test_data/TD-TC-009428.json) |
| TC-009429 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then | Single rule broken | Negative | requires_review | p.546; p.546; p.84 | 1 | Merchandise Return | [TD-TC-009429.step1.return.json](test_data/TD-TC-009429.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009429.step2.void-return.json](test_data/TD-TC-009429.step2.void-return.json) |
| TC-009430 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then | Single rule broken | Negative | requires_review | p.546; p.546; p.511 | 1 | Merchandise Return | [TD-TC-009430.step1.return.json](test_data/TD-TC-009430.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009430.step2.void-return.json](test_data/TD-TC-009430.step2.void-return.json) |
| TC-009431 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then | Valid flow | Positive | requires_review | p.546; p.546; BR-84-9 p.84 | 1 | Merchandise Return | [TD-TC-009431.step1.return.json](test_data/TD-TC-009431.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009431.step2.void-return.json](test_data/TD-TC-009431.step2.void-return.json) |
| TC-009432 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then | Invalid state transition | Negative | requires_review | p.546; p.511; p.83 | 1 | Merchandise Return | [TD-TC-009432.step1.return.json](test_data/TD-TC-009432.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009432.step2.void-return.json](test_data/TD-TC-009432.step2.void-return.json) |
|  |  |  |  |  | 3 | Void of a Merchandise Return | [TD-TC-009432.step3.void-return.json](test_data/TD-TC-009432.step3.void-return.json) |
| TC-009433 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then | Running total / state | Positive | requires_review | p.546; p.546; BR-181-1 p.181 | 1 | Merchandise Return | [TD-TC-009433.step1.return.json](test_data/TD-TC-009433.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009433.step2.void-return.json](test_data/TD-TC-009433.step2.void-return.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009433.step3.totals.json](test_data/TD-TC-009433.step3.totals.json) |
| TC-009434 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then | Running total / state | Positive | requires_review | p.546; BR-181-1 p.181; BR-183-1 p.183 | 1 | Merchandise Return | [TD-TC-009434.step1.return.json](test_data/TD-TC-009434.step1.return.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-009434.step2.totals.json](test_data/TD-TC-009434.step2.totals.json) |
| TC-009435 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return on a  | Interaction (pairwise) | Positive | needs_client_input | p.546; p.511; p.83 | 1 | Merchandise Return | [TD-TC-009435.json](test_data/TD-TC-009435.json) |
| TC-009436 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return (card | Response / oracle check | Negative | needs_client_input | p.546; BR-ATL105-TRANSARMOR-21-1 p.21; p.511 | 1 | Merchandise Return | [TD-TC-009436.json](test_data/TD-TC-009436.json) |
| TC-009731 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return Varia | Single rule broken | Negative | needs_client_input | BR-149-1 p.149; BR-146-2 p.146; BR-147-1 p.147 | 1 |  | [TD-TC-009731.json](test_data/TD-TC-009731.json) |

### SC-ATL105-D1464CF1 - BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contact Chip @ Petroleum · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009587 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS EMV Contact Chip Merchandise Return  | Happy path | Positive | needs_client_input | p.546; BR-ATL105-TRANSARMOR-21-1 p.21; p.511 | 1 | Merchandise Return | [TD-TC-009587.json](test_data/TD-TC-009587.json) |

### SC-ATL105-3104BAEA - BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contact Chip @ Supermarket · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-A9025C95 - BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contact Chip @ Utilities · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-7E915769 - BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contactless Chip @ General Retail · attended POS
- Status: valid; context status: general; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009437 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → | Happy path | Positive | needs_client_input | p.546; BR-ATL105-TRANSARMOR-21-1 p.21; p.511 | 1 | Merchandise Return | [TD-TC-009437.json](test_data/TD-TC-009437.json) |
| TC-009438 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return,  | Single rule broken | Negative | requires_review | p.546; p.546; p.84 | 1 | Merchandise Return | [TD-TC-009438.step1.return.json](test_data/TD-TC-009438.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009438.step2.void-return.json](test_data/TD-TC-009438.step2.void-return.json) |
| TC-009439 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return,  | Single rule broken | Negative | requires_review | p.546; p.546; p.511 | 1 | Merchandise Return | [TD-TC-009439.step1.return.json](test_data/TD-TC-009439.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009439.step2.void-return.json](test_data/TD-TC-009439.step2.void-return.json) |
| TC-009440 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return,  | Valid flow | Positive | requires_review | p.546; p.546; BR-84-9 p.84 | 1 | Merchandise Return | [TD-TC-009440.step1.return.json](test_data/TD-TC-009440.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009440.step2.void-return.json](test_data/TD-TC-009440.step2.void-return.json) |
| TC-009441 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return,  | Invalid state transition | Negative | requires_review | p.546; p.511; p.83 | 1 | Merchandise Return | [TD-TC-009441.step1.return.json](test_data/TD-TC-009441.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009441.step2.void-return.json](test_data/TD-TC-009441.step2.void-return.json) |
|  |  |  |  |  | 3 | Void of a Merchandise Return | [TD-TC-009441.step3.void-return.json](test_data/TD-TC-009441.step3.void-return.json) |
| TC-009442 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return,  | Running total / state | Positive | requires_review | p.546; p.546; BR-181-1 p.181 | 1 | Merchandise Return | [TD-TC-009442.step1.return.json](test_data/TD-TC-009442.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009442.step2.void-return.json](test_data/TD-TC-009442.step2.void-return.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009442.step3.totals.json](test_data/TD-TC-009442.step3.totals.json) |
| TC-009443 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return,  | Running total / state | Positive | requires_review | p.546; BR-181-1 p.181; BR-183-1 p.183 | 1 | Merchandise Return | [TD-TC-009443.step1.return.json](test_data/TD-TC-009443.step1.return.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-009443.step2.totals.json](test_data/TD-TC-009443.step2.totals.json) |
| TC-009444 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return o | Interaction (pairwise) | Positive | needs_client_input | p.546; p.511; p.83 | 1 | Merchandise Return | [TD-TC-009444.json](test_data/TD-TC-009444.json) |
| TC-009445 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return ( | Response / oracle check | Negative | needs_client_input | p.546; BR-ATL105-TRANSARMOR-21-1 p.21; p.511 | 1 | Merchandise Return | [TD-TC-009445.json](test_data/TD-TC-009445.json) |

### SC-ATL105-DC794243 - BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contactless Chip @ Petroleum · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009588 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS EMV Contactless Chip Merchandise Ret | Happy path | Positive | needs_client_input | p.546; BR-ATL105-TRANSARMOR-21-1 p.21; p.511 | 1 | Merchandise Return | [TD-TC-009588.json](test_data/TD-TC-009588.json) |

### SC-ATL105-7FF90FB7 - BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contactless Chip @ Supermarket · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-88B8EA02 - BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contactless Chip @ Utilities · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-975B8254 - BUYPASS ATL105 MasterCard Credit Merchandise Return – Magnetic Stripe @ General Retail · attended POS
- Status: spec_implied; context status: general; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009446 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return → appr | Happy path | Positive | needs_client_input | p.546; BR-ATL105-TRANSARMOR-21-1 p.21; p.511 | 1 | Merchandise Return | [TD-TC-009446.json](test_data/TD-TC-009446.json) |
| TC-009447 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then  | Single rule broken | Negative | needs_client_input | p.546; p.546; p.84 | 1 | Merchandise Return | [TD-TC-009447.step1.return.json](test_data/TD-TC-009447.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009447.step2.void-return.json](test_data/TD-TC-009447.step2.void-return.json) |
| TC-009448 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then  | Single rule broken | Negative | needs_client_input | p.546; p.546; p.511 | 1 | Merchandise Return | [TD-TC-009448.step1.return.json](test_data/TD-TC-009448.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009448.step2.void-return.json](test_data/TD-TC-009448.step2.void-return.json) |
| TC-009449 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then  | Valid flow | Positive | needs_client_input | p.546; p.546; BR-84-9 p.84 | 1 | Merchandise Return | [TD-TC-009449.step1.return.json](test_data/TD-TC-009449.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009449.step2.void-return.json](test_data/TD-TC-009449.step2.void-return.json) |
| TC-009450 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then  | Invalid state transition | Negative | needs_client_input | p.546; p.511; p.83 | 1 | Merchandise Return | [TD-TC-009450.step1.return.json](test_data/TD-TC-009450.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009450.step2.void-return.json](test_data/TD-TC-009450.step2.void-return.json) |
|  |  |  |  |  | 3 | Void of a Merchandise Return | [TD-TC-009450.step3.void-return.json](test_data/TD-TC-009450.step3.void-return.json) |
| TC-009451 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then  | Running total / state | Positive | requires_review | p.546; p.546; BR-181-1 p.181 | 1 | Merchandise Return | [TD-TC-009451.step1.return.json](test_data/TD-TC-009451.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009451.step2.void-return.json](test_data/TD-TC-009451.step2.void-return.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009451.step3.totals.json](test_data/TD-TC-009451.step3.totals.json) |
| TC-009452 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then  | Running total / state | Positive | requires_review | p.546; BR-181-1 p.181; BR-183-1 p.183 | 1 | Merchandise Return | [TD-TC-009452.step1.return.json](test_data/TD-TC-009452.step1.return.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-009452.step2.totals.json](test_data/TD-TC-009452.step2.totals.json) |
| TC-009453 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return (card  | Response / oracle check | Negative | needs_client_input | p.546; BR-ATL105-TRANSARMOR-21-1 p.21; p.511 | 1 | Merchandise Return | [TD-TC-009453.json](test_data/TD-TC-009453.json) |

### SC-ATL105-B3DE8567 - BUYPASS ATL105 MasterCard Credit Merchandise Return – Magnetic Stripe @ Petroleum · attended POS
- Status: spec_implied; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009589 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Magnetic Stripe Merchandise Return → | Happy path | Positive | needs_client_input | p.546; BR-ATL105-TRANSARMOR-21-1 p.21; p.511 | 1 | Merchandise Return | [TD-TC-009589.json](test_data/TD-TC-009589.json) |

### SC-ATL105-5446114B - BUYPASS ATL105 MasterCard Credit Merchandise Return – Magnetic Stripe @ Supermarket · attended POS
- Status: spec_implied; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-D9BBE155 - BUYPASS ATL105 MasterCard Credit Merchandise Return – Magnetic Stripe @ Utilities · attended POS
- Status: spec_implied; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-60C55097 - BUYPASS ATL105 MasterCard Credit Merchandise Return – Manual / Keyed @ General Retail · attended POS
- Status: valid; context status: general; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009464 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Merchandise Return → appro | Happy path | Positive | needs_client_input | p.546; BR-ATL105-TRANSARMOR-21-1 p.21; p.511 | 1 | Merchandise Return | [TD-TC-009464.json](test_data/TD-TC-009464.json) |
| TC-009465 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Merchandise Return, then V | Single rule broken | Negative | needs_client_input | p.546; p.546; p.84 | 1 | Merchandise Return | [TD-TC-009465.step1.return.json](test_data/TD-TC-009465.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009465.step2.void-return.json](test_data/TD-TC-009465.step2.void-return.json) |
| TC-009466 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Merchandise Return, then V | Single rule broken | Negative | needs_client_input | p.546; p.546; p.511 | 1 | Merchandise Return | [TD-TC-009466.step1.return.json](test_data/TD-TC-009466.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009466.step2.void-return.json](test_data/TD-TC-009466.step2.void-return.json) |
| TC-009467 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Merchandise Return, then V | Valid flow | Positive | needs_client_input | p.546; p.546; BR-84-9 p.84 | 1 | Merchandise Return | [TD-TC-009467.step1.return.json](test_data/TD-TC-009467.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009467.step2.void-return.json](test_data/TD-TC-009467.step2.void-return.json) |
| TC-009468 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Merchandise Return, then V | Invalid state transition | Negative | needs_client_input | p.546; p.511; p.83 | 1 | Merchandise Return | [TD-TC-009468.step1.return.json](test_data/TD-TC-009468.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009468.step2.void-return.json](test_data/TD-TC-009468.step2.void-return.json) |
|  |  |  |  |  | 3 | Void of a Merchandise Return | [TD-TC-009468.step3.void-return.json](test_data/TD-TC-009468.step3.void-return.json) |
| TC-009469 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Merchandise Return, then V | Running total / state | Positive | requires_review | p.546; p.546; BR-181-1 p.181 | 1 | Merchandise Return | [TD-TC-009469.step1.return.json](test_data/TD-TC-009469.step1.return.json) |
|  |  |  |  |  | 2 | Void of a Merchandise Return | [TD-TC-009469.step2.void-return.json](test_data/TD-TC-009469.step2.void-return.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009469.step3.totals.json](test_data/TD-TC-009469.step3.totals.json) |
| TC-009470 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Merchandise Return, then T | Running total / state | Positive | requires_review | p.546; BR-181-1 p.181; BR-183-1 p.183 | 1 | Merchandise Return | [TD-TC-009470.step1.return.json](test_data/TD-TC-009470.step1.return.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-009470.step2.totals.json](test_data/TD-TC-009470.step2.totals.json) |
| TC-009471 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Merchandise Return (card i | Response / oracle check | Negative | needs_client_input | p.546; BR-ATL105-TRANSARMOR-21-1 p.21; p.511 | 1 | Merchandise Return | [TD-TC-009471.json](test_data/TD-TC-009471.json) |

### SC-ATL105-DDF070B6 - BUYPASS ATL105 MasterCard Credit Merchandise Return – Manual / Keyed @ Petroleum · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009591 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Manual / Keyed Merchandise Return →  | Happy path | Positive | needs_client_input | p.546; BR-ATL105-TRANSARMOR-21-1 p.21; p.511 | 1 | Merchandise Return | [TD-TC-009591.json](test_data/TD-TC-009591.json) |

### SC-ATL105-9B63DA61 - BUYPASS ATL105 MasterCard Credit Merchandise Return – Manual / Keyed @ Supermarket · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-ABF3F8D8 - BUYPASS ATL105 MasterCard Credit Merchandise Return – Manual / Keyed @ Utilities · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-A0EF7F0D - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback @ General Retail · attended POS
- Status: valid; context status: general; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009059 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009059.json](test_data/TD-TC-009059.json) |
| TC-009061 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Curre | Happy path | Positive | needs_client_input | p.555; BR-572-3 p.572; p.511 | 1 | Purchase/Capture | [TD-TC-009061.json](test_data/TD-TC-009061.json) |
| TC-009062 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with User  | Happy path | Positive | needs_client_input | p.559; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-009062.json](test_data/TD-TC-009062.json) |
| TC-009063 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Card  | Happy path | Positive | needs_client_input | p.562; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-009063.json](test_data/TD-TC-009063.json) |
| TC-009065 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud | Happy path | Positive | needs_client_input | p.583; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-009065.json](test_data/TD-TC-009065.json) |
| TC-009066 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Count | Happy path | Positive | needs_client_input | p.583; BR-583-3 p.583; p.511 | 1 | Purchase/Capture | [TD-TC-009066.json](test_data/TD-TC-009066.json) |
| TC-009067 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardh | Happy path | Positive | needs_client_input | p.511; p.83; p.162 | 1 | Purchase/Capture | [TD-TC-009067.json](test_data/TD-TC-009067.json) |
| TC-009068 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Real  | Happy path | Positive | needs_client_input | p.613; BR-614-4 p.614; BR-614-8 p.614 | 1 | Purchase/Capture | [TD-TC-009068.json](test_data/TD-TC-009068.json) |
| TC-009072 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purc | Single rule broken | Negative | needs_client_input | p.546; p.546; p.84 | 1 | Purchase/Capture | [TD-TC-009072.step1.purchase.json](test_data/TD-TC-009072.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-009072.step2.reversal.json](test_data/TD-TC-009072.step2.reversal.json) |
| TC-009073 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purc | Single rule broken | Negative | needs_client_input | p.546; p.546; p.511 | 1 | Purchase/Capture | [TD-TC-009073.step1.purchase.json](test_data/TD-TC-009073.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-009073.step2.reversal.json](test_data/TD-TC-009073.step2.reversal.json) |
| TC-009074 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (no respon | Single rule broken | Negative | needs_client_input | p.546; p.39; p.40 | 1 | Purchase/Capture | [TD-TC-009074.step1.purchase.json](test_data/TD-TC-009074.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009074.step2.timeout-reversal.json](test_data/TD-TC-009074.step2.timeout-reversal.json) |
| TC-009075 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (no respon | Single rule broken | Negative | needs_client_input | p.546; p.39; p.40 | 1 | Purchase/Capture | [TD-TC-009075.step1.purchase.json](test_data/TD-TC-009075.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009075.step2.timeout-reversal.json](test_data/TD-TC-009075.step2.timeout-reversal.json) |
| TC-009076 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with cof = | Decision table | Positive | needs_client_input | BR-53-2 p.53; BR-56-8 p.56; BR-365-5 p.365 | 1 | Purchase/Capture | [TD-TC-009076.json](test_data/TD-TC-009076.json) |
| TC-009078 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with incre | Decision table | Positive | needs_client_input | BR-40-4 p.40; BR-40-13 p.40; BR-44-1 p.44 | 1 | Purchase/Capture | [TD-TC-009078.json](test_data/TD-TC-009078.json) |
| TC-009079 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purc | Valid flow | Positive | needs_client_input | p.546; p.546; BR-84-9 p.84 | 1 | Purchase/Capture | [TD-TC-009079.step1.purchase.json](test_data/TD-TC-009079.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-009079.step2.reversal.json](test_data/TD-TC-009079.step2.reversal.json) |
| TC-009080 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (no respon | Valid flow | Positive | needs_client_input | p.546; p.39; BR-40-9 p.40 | 1 | Purchase/Capture | [TD-TC-009080.step1.purchase.json](test_data/TD-TC-009080.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009080.step2.timeout-reversal.json](test_data/TD-TC-009080.step2.timeout-reversal.json) |
| TC-009081 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purc | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Purchase/Capture | [TD-TC-009081.step1.purchase.json](test_data/TD-TC-009081.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-009081.step2.void.json](test_data/TD-TC-009081.step2.void.json) |
| TC-009082 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purc | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Purchase/Capture | [TD-TC-009082.step1.purchase.json](test_data/TD-TC-009082.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009082.step2.split-tender.json](test_data/TD-TC-009082.step2.split-tender.json) |
| TC-009083 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (no respon | Invalid state transition | Negative | needs_client_input | p.546; BR-40-13 p.40; BR-39-1 p.39 | 1 | Purchase/Capture | [TD-TC-009083.step1.purchase.json](test_data/TD-TC-009083.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009083.step2.timeout-reversal.json](test_data/TD-TC-009083.step2.timeout-reversal.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009083.step3.timeout-reversal.json](test_data/TD-TC-009083.step3.timeout-reversal.json) |
| TC-009084 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_befo | Invalid state transition | Negative | needs_client_input | p.546; BR-40-13 p.40; p.511 | 1 | Purchase/Capture | [TD-TC-009084.step1.purchase.json](test_data/TD-TC-009084.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009084.step2.timeout-reversal.json](test_data/TD-TC-009084.step2.timeout-reversal.json) |
| TC-009085 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (late_resp | Fault / recovery | Positive | needs_client_input | BR-43-3 p.43; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-009085.step1.purchase.json](test_data/TD-TC-009085.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009085.step2.timeout-reversal.json](test_data/TD-TC-009085.step2.timeout-reversal.json) |
| TC-009086 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (late_resp | Fault / recovery | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Purchase/Capture | [TD-TC-009086.step1.purchase.json](test_data/TD-TC-009086.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009086.step2.timeout-reversal.json](test_data/TD-TC-009086.step2.timeout-reversal.json) |
| TC-009087 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (no respon | Fault / recovery | Positive | needs_client_input | BR-39-1 p.39; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-009087.step1.purchase.json](test_data/TD-TC-009087.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009087.step2.timeout-reversal.json](test_data/TD-TC-009087.step2.timeout-reversal.json) |
| TC-009088 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (no respon | Idempotency / duplicate / retry | Positive | needs_client_input | BR-47-1 p.47; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-009088.step1.purchase.json](test_data/TD-TC-009088.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009088.step2.timeout-reversal.json](test_data/TD-TC-009088.step2.timeout-reversal.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009088.step3.timeout-reversal.json](test_data/TD-TC-009088.step3.timeout-reversal.json) |
|  |  |  |  |  | 4 | Time-out Reversal | [TD-TC-009088.step4.timeout-reversal.json](test_data/TD-TC-009088.step4.timeout-reversal.json) |
| TC-009089 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purc | Running total / state | Positive | requires_review | p.546; p.546; BR-181-1 p.181 | 1 | Purchase/Capture | [TD-TC-009089.step1.purchase.json](test_data/TD-TC-009089.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-009089.step2.reversal.json](test_data/TD-TC-009089.step2.reversal.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009089.step3.totals.json](test_data/TD-TC-009089.step3.totals.json) |
| TC-009090 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Tota | Running total / state | Positive | requires_review | p.545; BR-181-1 p.181; BR-183-1 p.183 | 1 | Purchase/Capture | [TD-TC-009090.step1.purchase.json](test_data/TD-TC-009090.step1.purchase.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-009090.step2.totals.json](test_data/TD-TC-009090.step2.totals.json) |
| TC-009091 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture on a POS t | Interaction (pairwise) | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-FISERV-EMV-GUIDE-50-5 p.50 | 1 | Purchase/Capture | [TD-TC-009091.json](test_data/TD-TC-009091.json) |
| TC-009092 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (Real Time | Response / oracle check | Positive | needs_client_input | BR-315-6 p.315; BR-317-5 p.317; BR-317-9 p.317 | 1 | Purchase/Capture | [TD-TC-009092.json](test_data/TD-TC-009092.json) |
| TC-009093 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (Transacti | Response / oracle check | Positive | needs_client_input | BR-94-5 p.94; BR-607-3 p.607; p.511 | 1 | Purchase/Capture | [TD-TC-009093.json](test_data/TD-TC-009093.json) |
| TC-009094 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (card issu | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009094.json](test_data/TD-TC-009094.json) |
| TC-009095 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture sending Me | Response / oracle check | Positive | needs_client_input | BR-664-4 p.664; BR-545-5 p.545; BR-663-1 p.663 | 1 | Purchase/Capture | [TD-TC-009095.json](test_data/TD-TC-009095.json) |
| TC-009096 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture sending av | Response / oracle check | Positive | needs_client_input | BR-ATL105-TRANSARMOR-52-3 p.52; BR-240-1 p.240; BR-252-3 p.252 | 1 | Purchase/Capture | [TD-TC-009096.json](test_data/TD-TC-009096.json) |

### SC-ATL105-0B4F31B7 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback @ Hospitality · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009532 BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Chip Fallback Purchase/Capture → a | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009532.json](test_data/TD-TC-009532.json) |
| TC-009533 BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Chip Fallback Purchase/Capture (ca | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009533.json](test_data/TD-TC-009533.json) |

### SC-ATL105-2FB57EC0 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback @ Merchant category 6051 (cryptocurrency purchase) · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009708 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 6051 POS Chip Fallback Purchase/Capture → appr | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009708.json](test_data/TD-TC-009708.json) |

### SC-ATL105-1CC160A6 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback @ Merchant category 6211 (high risk security) · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009715 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 6211 POS Chip Fallback Purchase/Capture → appr | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009715.json](test_data/TD-TC-009715.json) |

### SC-ATL105-00955B6A - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback @ Petroleum · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009567 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Chip Fallback Purchase/Capture → app | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009567.json](test_data/TD-TC-009567.json) |
| TC-009568 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then | Invalid state transition | Negative | needs_client_input | p.546; BR-BUYPASS-PIPS-30-3 p.30; p.511 | 1 | Purchase/Capture | [TD-TC-009568.step1.purchase.json](test_data/TD-TC-009568.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-009568.step2.reversal.json](test_data/TD-TC-009568.step2.reversal.json) |
|  |  |  |  |  | 3 | Purchase Reversal | [TD-TC-009568.step3.reversal.json](test_data/TD-TC-009568.step3.reversal.json) |
| TC-009569 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Chip Fallback Purchase/Capture (card | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009569.json](test_data/TD-TC-009569.json) |

### SC-ATL105-8A82A179 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback @ Supermarket · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-6964A6BF - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback @ Utilities · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-EBD811C6 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe @ General Retail · attended POS
- Status: valid; context status: general; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-008980 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capt | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-008980.json](test_data/TD-TC-008980.json) |
| TC-008982 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capt | Happy path | Positive | needs_client_input | p.555; BR-572-3 p.572; p.511 | 1 | Purchase/Capture | [TD-TC-008982.json](test_data/TD-TC-008982.json) |
| TC-008983 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capt | Happy path | Positive | needs_client_input | p.559; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-008983.json](test_data/TD-TC-008983.json) |
| TC-008984 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capt | Happy path | Positive | needs_client_input | p.562; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-008984.json](test_data/TD-TC-008984.json) |
| TC-008986 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capt | Happy path | Positive | needs_client_input | p.583; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-008986.json](test_data/TD-TC-008986.json) |
| TC-008987 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capt | Happy path | Positive | needs_client_input | p.583; BR-583-3 p.583; p.511 | 1 | Purchase/Capture | [TD-TC-008987.json](test_data/TD-TC-008987.json) |
| TC-008988 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capt | Happy path | Positive | needs_client_input | p.511; p.83; p.86 | 1 | Purchase/Capture | [TD-TC-008988.json](test_data/TD-TC-008988.json) |
| TC-008989 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capt | Happy path | Positive | needs_client_input | p.613; BR-614-4 p.614; BR-614-8 p.614 | 1 | Purchase/Capture | [TD-TC-008989.json](test_data/TD-TC-008989.json) |
| TC-008993 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capt | Single rule broken | Negative | needs_client_input | p.546; p.546; p.84 | 1 | Purchase/Capture | [TD-TC-008993.step1.purchase.json](test_data/TD-TC-008993.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-008993.step2.reversal.json](test_data/TD-TC-008993.step2.reversal.json) |
| TC-008994 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capt | Single rule broken | Negative | needs_client_input | p.546; p.546; p.511 | 1 | Purchase/Capture | [TD-TC-008994.step1.purchase.json](test_data/TD-TC-008994.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-008994.step2.reversal.json](test_data/TD-TC-008994.step2.reversal.json) |
| TC-008995 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capt | Single rule broken | Negative | needs_client_input | p.546; p.39; p.40 | 1 | Purchase/Capture | [TD-TC-008995.step1.purchase.json](test_data/TD-TC-008995.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-008995.step2.timeout-reversal.json](test_data/TD-TC-008995.step2.timeout-reversal.json) |
| TC-008996 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capt | Single rule broken | Negative | needs_client_input | p.546; p.39; p.40 | 1 | Purchase/Capture | [TD-TC-008996.step1.purchase.json](test_data/TD-TC-008996.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-008996.step2.timeout-reversal.json](test_data/TD-TC-008996.step2.timeout-reversal.json) |
| TC-008997 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capt | Decision table | Positive | needs_client_input | BR-53-2 p.53; BR-56-8 p.56; BR-365-5 p.365 | 1 | Purchase/Capture | [TD-TC-008997.json](test_data/TD-TC-008997.json) |
| TC-008999 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capt | Decision table | Positive | needs_client_input | BR-40-4 p.40; BR-40-13 p.40; BR-44-1 p.44 | 1 | Purchase/Capture | [TD-TC-008999.json](test_data/TD-TC-008999.json) |
| TC-009000 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capt | Decision table | Positive | blocked_verification | BR-81-3 p.81; BR-94-6 p.94; BR-95-3 p.95 | 1 | Purchase/Capture | [TD-TC-009000.json](test_data/TD-TC-009000.json) |
| TC-009001 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capt | Valid flow | Positive | needs_client_input | p.546; p.546; BR-84-9 p.84 | 1 | Purchase/Capture | [TD-TC-009001.step1.purchase.json](test_data/TD-TC-009001.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-009001.step2.reversal.json](test_data/TD-TC-009001.step2.reversal.json) |
| TC-009002 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capt | Valid flow | Positive | needs_client_input | p.546; p.39; BR-40-9 p.40 | 1 | Purchase/Capture | [TD-TC-009002.step1.purchase.json](test_data/TD-TC-009002.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009002.step2.timeout-reversal.json](test_data/TD-TC-009002.step2.timeout-reversal.json) |
| TC-009003 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capt | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Purchase/Capture | [TD-TC-009003.step1.purchase.json](test_data/TD-TC-009003.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-009003.step2.void.json](test_data/TD-TC-009003.step2.void.json) |
| TC-009004 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capt | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Purchase/Capture | [TD-TC-009004.step1.purchase.json](test_data/TD-TC-009004.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009004.step2.split-tender.json](test_data/TD-TC-009004.step2.split-tender.json) |
| TC-009005 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capt | Invalid state transition | Negative | needs_client_input | p.546; BR-40-13 p.40; BR-39-1 p.39 | 1 | Purchase/Capture | [TD-TC-009005.step1.purchase.json](test_data/TD-TC-009005.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009005.step2.timeout-reversal.json](test_data/TD-TC-009005.step2.timeout-reversal.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009005.step3.timeout-reversal.json](test_data/TD-TC-009005.step3.timeout-reversal.json) |
| TC-009006 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capt | Invalid state transition | Negative | needs_client_input | p.546; BR-40-13 p.40; p.511 | 1 | Purchase/Capture | [TD-TC-009006.step1.purchase.json](test_data/TD-TC-009006.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009006.step2.timeout-reversal.json](test_data/TD-TC-009006.step2.timeout-reversal.json) |
| TC-009007 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capt | Fault / recovery | Positive | needs_client_input | BR-43-3 p.43; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-009007.step1.purchase.json](test_data/TD-TC-009007.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009007.step2.timeout-reversal.json](test_data/TD-TC-009007.step2.timeout-reversal.json) |
| TC-009008 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capt | Fault / recovery | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Purchase/Capture | [TD-TC-009008.step1.purchase.json](test_data/TD-TC-009008.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009008.step2.timeout-reversal.json](test_data/TD-TC-009008.step2.timeout-reversal.json) |
| TC-009009 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capt | Fault / recovery | Positive | needs_client_input | BR-39-1 p.39; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-009009.step1.purchase.json](test_data/TD-TC-009009.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009009.step2.timeout-reversal.json](test_data/TD-TC-009009.step2.timeout-reversal.json) |
| TC-009010 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capt | Idempotency / duplicate / retry | Positive | needs_client_input | BR-47-1 p.47; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-009010.step1.purchase.json](test_data/TD-TC-009010.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009010.step2.timeout-reversal.json](test_data/TD-TC-009010.step2.timeout-reversal.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009010.step3.timeout-reversal.json](test_data/TD-TC-009010.step3.timeout-reversal.json) |
|  |  |  |  |  | 4 | Time-out Reversal | [TD-TC-009010.step4.timeout-reversal.json](test_data/TD-TC-009010.step4.timeout-reversal.json) |
| TC-009011 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capt | Running total / state | Positive | requires_review | p.546; p.546; BR-181-1 p.181 | 1 | Purchase/Capture | [TD-TC-009011.step1.purchase.json](test_data/TD-TC-009011.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-009011.step2.reversal.json](test_data/TD-TC-009011.step2.reversal.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009011.step3.totals.json](test_data/TD-TC-009011.step3.totals.json) |
| TC-009012 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capt | Running total / state | Positive | requires_review | p.545; BR-181-1 p.181; BR-183-1 p.183 | 1 | Purchase/Capture | [TD-TC-009012.step1.purchase.json](test_data/TD-TC-009012.step1.purchase.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-009012.step2.totals.json](test_data/TD-TC-009012.step2.totals.json) |
| TC-009013 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capt | Interaction (pairwise) | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-FISERV-EMV-GUIDE-50-5 p.50 | 1 | Purchase/Capture | [TD-TC-009013.json](test_data/TD-TC-009013.json) |
| TC-009014 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capt | Response / oracle check | Positive | needs_client_input | BR-315-6 p.315; BR-317-5 p.317; BR-317-9 p.317 | 1 | Purchase/Capture | [TD-TC-009014.json](test_data/TD-TC-009014.json) |
| TC-009015 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capt | Response / oracle check | Positive | needs_client_input | BR-94-5 p.94; BR-607-3 p.607; p.511 | 1 | Purchase/Capture | [TD-TC-009015.json](test_data/TD-TC-009015.json) |
| TC-009016 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capt | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009016.json](test_data/TD-TC-009016.json) |
| TC-009017 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capt | Response / oracle check | Positive | needs_client_input | BR-664-4 p.664; BR-545-5 p.545; BR-663-1 p.663 | 1 | Purchase/Capture | [TD-TC-009017.json](test_data/TD-TC-009017.json) |
| TC-009018 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capt | Response / oracle check | Positive | needs_client_input | BR-ATL105-TRANSARMOR-52-3 p.52; BR-240-1 p.240; BR-252-3 p.252 | 1 | Purchase/Capture | [TD-TC-009018.json](test_data/TD-TC-009018.json) |

### SC-ATL105-DDB01831 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe @ General Retail · unattended CAT
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-354E7BE3 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe @ Hospitality · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009528 BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Contactless Magnetic Stripe Purcha | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009528.json](test_data/TD-TC-009528.json) |
| TC-009529 BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Contactless Magnetic Stripe Purcha | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009529.json](test_data/TD-TC-009529.json) |

### SC-ATL105-C679544C - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe @ Hospitality · unattended CAT
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-41B94458 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe @ Merchant category 5542 (Automated Fuel Dispensers) · unattended CAT
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009695 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT Contactless Magnetic Stripe Purchase/ | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009695.json](test_data/TD-TC-009695.json) |
| TC-009696 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT Contactless Magnetic Stripe Purchase/ | Valid flow | Positive | needs_client_input | p.546; p.39; BR-40-9 p.40 | 1 | Purchase/Capture | [TD-TC-009696.step1.purchase.json](test_data/TD-TC-009696.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009696.step2.timeout-reversal.json](test_data/TD-TC-009696.step2.timeout-reversal.json) |
| TC-009697 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT Contactless Magnetic Stripe Purchase/ | Invalid state transition | Negative | needs_client_input | p.546; BR-40-13 p.40; BR-39-1 p.39 | 1 | Purchase/Capture | [TD-TC-009697.step1.purchase.json](test_data/TD-TC-009697.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009697.step2.timeout-reversal.json](test_data/TD-TC-009697.step2.timeout-reversal.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009697.step3.timeout-reversal.json](test_data/TD-TC-009697.step3.timeout-reversal.json) |
| TC-009698 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT Contactless Magnetic Stripe Purchase/ | Invalid state transition | Negative | needs_client_input | p.546; BR-40-13 p.40; p.511 | 1 | Purchase/Capture | [TD-TC-009698.step1.purchase.json](test_data/TD-TC-009698.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009698.step2.timeout-reversal.json](test_data/TD-TC-009698.step2.timeout-reversal.json) |

### SC-ATL105-71D768CE - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe @ Merchant category 6051 (cryptocurrency purchase) · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009706 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 6051 POS Contactless Magnetic Stripe Purchase/ | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009706.json](test_data/TD-TC-009706.json) |

### SC-ATL105-7B5C5BF1 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe @ Merchant category 6211 (high risk security) · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009713 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 6211 POS Contactless Magnetic Stripe Purchase/ | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009713.json](test_data/TD-TC-009713.json) |

### SC-ATL105-000F41EE - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe @ Petroleum · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009561 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009561.json](test_data/TD-TC-009561.json) |
| TC-009562 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase | Invalid state transition | Negative | needs_client_input | p.546; BR-BUYPASS-PIPS-30-3 p.30; p.511 | 1 | Purchase/Capture | [TD-TC-009562.step1.purchase.json](test_data/TD-TC-009562.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-009562.step2.reversal.json](test_data/TD-TC-009562.step2.reversal.json) |
|  |  |  |  |  | 3 | Purchase Reversal | [TD-TC-009562.step3.reversal.json](test_data/TD-TC-009562.step3.reversal.json) |
| TC-009563 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009563.json](test_data/TD-TC-009563.json) |

### SC-ATL105-120C1A07 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe @ Petroleum · unattended CAT (fuel machine)
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009611 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009611.json](test_data/TD-TC-009611.json) |
| TC-009612 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase | Valid flow | Positive | needs_client_input | p.546; p.39; BR-40-9 p.40 | 1 | Purchase/Capture | [TD-TC-009612.step1.purchase.json](test_data/TD-TC-009612.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009612.step2.timeout-reversal.json](test_data/TD-TC-009612.step2.timeout-reversal.json) |
| TC-009613 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase | Invalid state transition | Negative | needs_client_input | p.546; BR-40-13 p.40; BR-39-1 p.39 | 1 | Purchase/Capture | [TD-TC-009613.step1.purchase.json](test_data/TD-TC-009613.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009613.step2.timeout-reversal.json](test_data/TD-TC-009613.step2.timeout-reversal.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009613.step3.timeout-reversal.json](test_data/TD-TC-009613.step3.timeout-reversal.json) |
| TC-009614 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase | Invalid state transition | Negative | needs_client_input | p.546; BR-40-13 p.40; p.511 | 1 | Purchase/Capture | [TD-TC-009614.step1.purchase.json](test_data/TD-TC-009614.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009614.step2.timeout-reversal.json](test_data/TD-TC-009614.step2.timeout-reversal.json) |
| TC-009615 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009615.json](test_data/TD-TC-009615.json) |

### SC-ATL105-8B9E2091 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe @ Supermarket · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-3EE3082B - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe @ Supermarket · unattended CAT
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-7FBABC84 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe @ Utilities · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-053D91ED - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe @ Utilities · unattended CAT
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-67649BC0 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device @ General Retail · attended POS
- Status: unconfirmed; context status: general; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009139 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purcha | Happy path | Positive | pending_sme | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009139.json](test_data/TD-TC-009139.json) |
| TC-009141 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purcha | Happy path | Positive | pending_sme | p.555; BR-572-3 p.572; p.511 | 1 | Purchase/Capture | [TD-TC-009141.json](test_data/TD-TC-009141.json) |
| TC-009142 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purcha | Happy path | Positive | pending_sme | p.559; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-009142.json](test_data/TD-TC-009142.json) |
| TC-009143 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purcha | Happy path | Positive | pending_sme | p.562; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-009143.json](test_data/TD-TC-009143.json) |
| TC-009145 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purcha | Happy path | Positive | pending_sme | p.583; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-009145.json](test_data/TD-TC-009145.json) |
| TC-009146 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purcha | Happy path | Positive | pending_sme | p.583; BR-583-3 p.583; p.511 | 1 | Purchase/Capture | [TD-TC-009146.json](test_data/TD-TC-009146.json) |
| TC-009147 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purcha | Happy path | Positive | pending_sme | p.511; p.83; p.83 | 1 | Purchase/Capture | [TD-TC-009147.json](test_data/TD-TC-009147.json) |
| TC-009148 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purcha | Happy path | Positive | pending_sme | p.613; BR-614-4 p.614; BR-614-8 p.614 | 1 | Purchase/Capture | [TD-TC-009148.json](test_data/TD-TC-009148.json) |
| TC-009152 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purcha | Single rule broken | Negative | pending_sme | p.546; p.546; p.84 | 1 | Purchase/Capture | [TD-TC-009152.step1.purchase.json](test_data/TD-TC-009152.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-009152.step2.reversal.json](test_data/TD-TC-009152.step2.reversal.json) |
| TC-009153 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purcha | Single rule broken | Negative | pending_sme | p.546; p.546; p.511 | 1 | Purchase/Capture | [TD-TC-009153.step1.purchase.json](test_data/TD-TC-009153.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-009153.step2.reversal.json](test_data/TD-TC-009153.step2.reversal.json) |
| TC-009154 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purcha | Single rule broken | Negative | pending_sme | p.546; p.39; p.40 | 1 | Purchase/Capture | [TD-TC-009154.step1.purchase.json](test_data/TD-TC-009154.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009154.step2.timeout-reversal.json](test_data/TD-TC-009154.step2.timeout-reversal.json) |
| TC-009155 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purcha | Single rule broken | Negative | pending_sme | p.546; p.39; p.40 | 1 | Purchase/Capture | [TD-TC-009155.step1.purchase.json](test_data/TD-TC-009155.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009155.step2.timeout-reversal.json](test_data/TD-TC-009155.step2.timeout-reversal.json) |
| TC-009156 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purcha | Decision table | Positive | pending_sme | BR-53-2 p.53; BR-56-8 p.56; BR-365-5 p.365 | 1 | Purchase/Capture | [TD-TC-009156.json](test_data/TD-TC-009156.json) |
| TC-009158 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purcha | Decision table | Positive | pending_sme | BR-40-4 p.40; BR-40-13 p.40; BR-44-1 p.44 | 1 | Purchase/Capture | [TD-TC-009158.json](test_data/TD-TC-009158.json) |
| TC-009159 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purcha | Valid flow | Positive | pending_sme | p.546; p.546; BR-84-9 p.84 | 1 | Purchase/Capture | [TD-TC-009159.step1.purchase.json](test_data/TD-TC-009159.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-009159.step2.reversal.json](test_data/TD-TC-009159.step2.reversal.json) |
| TC-009160 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purcha | Valid flow | Positive | pending_sme | p.546; p.39; BR-40-9 p.40 | 1 | Purchase/Capture | [TD-TC-009160.step1.purchase.json](test_data/TD-TC-009160.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009160.step2.timeout-reversal.json](test_data/TD-TC-009160.step2.timeout-reversal.json) |
| TC-009161 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purcha | Valid flow | Positive | pending_sme | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Purchase/Capture | [TD-TC-009161.step1.purchase.json](test_data/TD-TC-009161.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-009161.step2.void.json](test_data/TD-TC-009161.step2.void.json) |
| TC-009162 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purcha | Valid flow | Positive | pending_sme | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Purchase/Capture | [TD-TC-009162.step1.purchase.json](test_data/TD-TC-009162.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009162.step2.split-tender.json](test_data/TD-TC-009162.step2.split-tender.json) |
| TC-009163 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purcha | Invalid state transition | Negative | pending_sme | p.546; BR-40-13 p.40; BR-39-1 p.39 | 1 | Purchase/Capture | [TD-TC-009163.step1.purchase.json](test_data/TD-TC-009163.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009163.step2.timeout-reversal.json](test_data/TD-TC-009163.step2.timeout-reversal.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009163.step3.timeout-reversal.json](test_data/TD-TC-009163.step3.timeout-reversal.json) |
| TC-009164 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purcha | Invalid state transition | Negative | pending_sme | p.546; BR-40-13 p.40; p.511 | 1 | Purchase/Capture | [TD-TC-009164.step1.purchase.json](test_data/TD-TC-009164.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009164.step2.timeout-reversal.json](test_data/TD-TC-009164.step2.timeout-reversal.json) |
| TC-009165 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purcha | Fault / recovery | Positive | pending_sme | BR-43-3 p.43; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-009165.step1.purchase.json](test_data/TD-TC-009165.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009165.step2.timeout-reversal.json](test_data/TD-TC-009165.step2.timeout-reversal.json) |
| TC-009166 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purcha | Fault / recovery | Positive | pending_sme | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Purchase/Capture | [TD-TC-009166.step1.purchase.json](test_data/TD-TC-009166.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009166.step2.timeout-reversal.json](test_data/TD-TC-009166.step2.timeout-reversal.json) |
| TC-009167 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purcha | Fault / recovery | Positive | pending_sme | BR-39-1 p.39; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-009167.step1.purchase.json](test_data/TD-TC-009167.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009167.step2.timeout-reversal.json](test_data/TD-TC-009167.step2.timeout-reversal.json) |
| TC-009168 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purcha | Idempotency / duplicate / retry | Positive | pending_sme | BR-47-1 p.47; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-009168.step1.purchase.json](test_data/TD-TC-009168.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009168.step2.timeout-reversal.json](test_data/TD-TC-009168.step2.timeout-reversal.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009168.step3.timeout-reversal.json](test_data/TD-TC-009168.step3.timeout-reversal.json) |
|  |  |  |  |  | 4 | Time-out Reversal | [TD-TC-009168.step4.timeout-reversal.json](test_data/TD-TC-009168.step4.timeout-reversal.json) |
| TC-009169 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purcha | Running total / state | Positive | pending_sme | p.546; p.546; BR-181-1 p.181 | 1 | Purchase/Capture | [TD-TC-009169.step1.purchase.json](test_data/TD-TC-009169.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-009169.step2.reversal.json](test_data/TD-TC-009169.step2.reversal.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009169.step3.totals.json](test_data/TD-TC-009169.step3.totals.json) |
| TC-009170 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purcha | Running total / state | Positive | pending_sme | p.545; BR-181-1 p.181; BR-183-1 p.183 | 1 | Purchase/Capture | [TD-TC-009170.step1.purchase.json](test_data/TD-TC-009170.step1.purchase.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-009170.step2.totals.json](test_data/TD-TC-009170.step2.totals.json) |
| TC-009171 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purcha | Interaction (pairwise) | Positive | pending_sme | p.545; BR-83-2 p.83; BR-FISERV-EMV-GUIDE-50-5 p.50 | 1 | Purchase/Capture | [TD-TC-009171.json](test_data/TD-TC-009171.json) |
| TC-009172 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purcha | Response / oracle check | Positive | pending_sme | BR-315-6 p.315; BR-317-5 p.317; BR-317-9 p.317 | 1 | Purchase/Capture | [TD-TC-009172.json](test_data/TD-TC-009172.json) |
| TC-009173 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purcha | Response / oracle check | Positive | pending_sme | BR-94-5 p.94; BR-607-3 p.607; p.511 | 1 | Purchase/Capture | [TD-TC-009173.json](test_data/TD-TC-009173.json) |
| TC-009174 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purcha | Response / oracle check | Negative | pending_sme | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009174.json](test_data/TD-TC-009174.json) |
| TC-009175 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purcha | Response / oracle check | Positive | pending_sme | BR-664-4 p.664; BR-545-5 p.545; BR-663-1 p.663 | 1 | Purchase/Capture | [TD-TC-009175.json](test_data/TD-TC-009175.json) |
| TC-009176 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purcha | Response / oracle check | Positive | pending_sme | BR-ATL105-TRANSARMOR-52-3 p.52; BR-240-1 p.240; BR-252-3 p.252 | 1 | Purchase/Capture | [TD-TC-009176.json](test_data/TD-TC-009176.json) |

### SC-ATL105-ACA8835B - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device @ General Retail · unattended CAT
- Status: unconfirmed; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-1DAA6F93 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device @ Hospitality · attended POS
- Status: unconfirmed; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009534 BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Contactless Mobile Commerce Device | Happy path | Positive | pending_sme | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009534.json](test_data/TD-TC-009534.json) |
| TC-009535 BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Contactless Mobile Commerce Device | Response / oracle check | Negative | pending_sme | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009535.json](test_data/TD-TC-009535.json) |

### SC-ATL105-67352694 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device @ Hospitality · unattended CAT
- Status: unconfirmed; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-7C4EE598 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device @ Merchant category 5542 (Automated Fuel Dispensers) · unattended CAT
- Status: unconfirmed; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009699 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT Contactless Mobile Commerce Device Pu | Happy path | Positive | pending_sme | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009699.json](test_data/TD-TC-009699.json) |
| TC-009700 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT Contactless Mobile Commerce Device Pu | Valid flow | Positive | pending_sme | p.546; p.39; BR-40-9 p.40 | 1 | Purchase/Capture | [TD-TC-009700.step1.purchase.json](test_data/TD-TC-009700.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009700.step2.timeout-reversal.json](test_data/TD-TC-009700.step2.timeout-reversal.json) |
| TC-009701 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT Contactless Mobile Commerce Device Pu | Invalid state transition | Negative | pending_sme | p.546; BR-40-13 p.40; BR-39-1 p.39 | 1 | Purchase/Capture | [TD-TC-009701.step1.purchase.json](test_data/TD-TC-009701.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009701.step2.timeout-reversal.json](test_data/TD-TC-009701.step2.timeout-reversal.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009701.step3.timeout-reversal.json](test_data/TD-TC-009701.step3.timeout-reversal.json) |
| TC-009702 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT Contactless Mobile Commerce Device Pu | Invalid state transition | Negative | pending_sme | p.546; BR-40-13 p.40; p.511 | 1 | Purchase/Capture | [TD-TC-009702.step1.purchase.json](test_data/TD-TC-009702.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009702.step2.timeout-reversal.json](test_data/TD-TC-009702.step2.timeout-reversal.json) |

### SC-ATL105-C1EFED34 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device @ Merchant category 6051 (cryptocurrency purchase) · attended POS
- Status: unconfirmed; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009709 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 6051 POS Contactless Mobile Commerce Device Pu | Happy path | Positive | pending_sme | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009709.json](test_data/TD-TC-009709.json) |

### SC-ATL105-EB7AFA8C - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device @ Merchant category 6211 (high risk security) · attended POS
- Status: unconfirmed; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009716 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 6211 POS Contactless Mobile Commerce Device Pu | Happy path | Positive | pending_sme | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009716.json](test_data/TD-TC-009716.json) |

### SC-ATL105-6070CD4F - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device @ Petroleum · attended POS
- Status: unconfirmed; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009570 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Contactless Mobile Commerce Device P | Happy path | Positive | pending_sme | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009570.json](test_data/TD-TC-009570.json) |
| TC-009571 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Contactless Mobile Commerce Device P | Invalid state transition | Negative | pending_sme | p.546; BR-BUYPASS-PIPS-30-3 p.30; p.511 | 1 | Purchase/Capture | [TD-TC-009571.step1.purchase.json](test_data/TD-TC-009571.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-009571.step2.reversal.json](test_data/TD-TC-009571.step2.reversal.json) |
|  |  |  |  |  | 3 | Purchase Reversal | [TD-TC-009571.step3.reversal.json](test_data/TD-TC-009571.step3.reversal.json) |
| TC-009572 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Contactless Mobile Commerce Device P | Response / oracle check | Negative | pending_sme | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009572.json](test_data/TD-TC-009572.json) |

### SC-ATL105-74D4DC2F - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device @ Petroleum · unattended CAT (fuel machine)
- Status: unconfirmed; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009616 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device P | Happy path | Positive | pending_sme | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009616.json](test_data/TD-TC-009616.json) |
| TC-009617 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device P | Valid flow | Positive | pending_sme | p.546; p.39; BR-40-9 p.40 | 1 | Purchase/Capture | [TD-TC-009617.step1.purchase.json](test_data/TD-TC-009617.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009617.step2.timeout-reversal.json](test_data/TD-TC-009617.step2.timeout-reversal.json) |
| TC-009618 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device P | Invalid state transition | Negative | pending_sme | p.546; BR-40-13 p.40; BR-39-1 p.39 | 1 | Purchase/Capture | [TD-TC-009618.step1.purchase.json](test_data/TD-TC-009618.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009618.step2.timeout-reversal.json](test_data/TD-TC-009618.step2.timeout-reversal.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009618.step3.timeout-reversal.json](test_data/TD-TC-009618.step3.timeout-reversal.json) |
| TC-009619 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device P | Invalid state transition | Negative | pending_sme | p.546; BR-40-13 p.40; p.511 | 1 | Purchase/Capture | [TD-TC-009619.step1.purchase.json](test_data/TD-TC-009619.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009619.step2.timeout-reversal.json](test_data/TD-TC-009619.step2.timeout-reversal.json) |
| TC-009620 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device P | Response / oracle check | Negative | pending_sme | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009620.json](test_data/TD-TC-009620.json) |

### SC-ATL105-57B55A9C - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device @ Supermarket · attended POS
- Status: unconfirmed; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-B4D86B80 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device @ Supermarket · unattended CAT
- Status: unconfirmed; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-AE1C3A5C - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device @ Utilities · attended POS
- Status: unconfirmed; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-2469B825 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device @ Utilities · unattended CAT
- Status: unconfirmed; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-DA88DB74 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File @ Credential on File · customer present; card not present
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009098 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture, then | Happy path | Positive | needs_client_input | p.561; BR-85-4 p.85; BR-561-1 p.561 | 1 | Purchase/Capture | [TD-TC-009098.step1.purchase.json](test_data/TD-TC-009098.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-009098.step2.reversal.json](test_data/TD-TC-009098.step2.reversal.json) |
| TC-009099 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture → app | Happy path | Positive | needs_client_input | BR-83-1 p.83; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-009099.json](test_data/TD-TC-009099.json) |
| TC-009101 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with  | Happy path | Positive | needs_client_input | p.555; BR-572-3 p.572; p.511 | 1 | Purchase/Capture | [TD-TC-009101.json](test_data/TD-TC-009101.json) |
| TC-009102 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with  | Happy path | Positive | needs_client_input | p.559; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-009102.json](test_data/TD-TC-009102.json) |
| TC-009103 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with  | Happy path | Positive | needs_client_input | p.562; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-009103.json](test_data/TD-TC-009103.json) |
| TC-009105 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with  | Happy path | Positive | needs_client_input | p.583; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-009105.json](test_data/TD-TC-009105.json) |
| TC-009106 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with  | Happy path | Positive | needs_client_input | p.583; BR-583-3 p.583; p.511 | 1 | Purchase/Capture | [TD-TC-009106.json](test_data/TD-TC-009106.json) |
| TC-009107 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with  | Happy path | Positive | needs_client_input | p.511; p.83; p.638 | 1 | Purchase/Capture | [TD-TC-009107.json](test_data/TD-TC-009107.json) |
| TC-009108 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with  | Happy path | Positive | needs_client_input | BR-728-2 p.728; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-009108.json](test_data/TD-TC-009108.json) |
| TC-009112 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture, then | Single rule broken | Negative | needs_client_input | p.546; p.546; p.84 | 1 | Purchase/Capture | [TD-TC-009112.step1.purchase.json](test_data/TD-TC-009112.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-009112.step2.reversal.json](test_data/TD-TC-009112.step2.reversal.json) |
| TC-009113 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture, then | Single rule broken | Negative | needs_client_input | p.546; p.546; p.511 | 1 | Purchase/Capture | [TD-TC-009113.step1.purchase.json](test_data/TD-TC-009113.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-009113.step2.reversal.json](test_data/TD-TC-009113.step2.reversal.json) |
| TC-009114 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture (no r | Single rule broken | Negative | needs_client_input | p.546; p.39; p.40 | 1 | Purchase/Capture | [TD-TC-009114.step1.purchase.json](test_data/TD-TC-009114.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009114.step2.timeout-reversal.json](test_data/TD-TC-009114.step2.timeout-reversal.json) |
| TC-009115 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture (no r | Single rule broken | Negative | needs_client_input | p.546; p.39; p.40 | 1 | Purchase/Capture | [TD-TC-009115.step1.purchase.json](test_data/TD-TC-009115.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009115.step2.timeout-reversal.json](test_data/TD-TC-009115.step2.timeout-reversal.json) |
| TC-009116 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with  | Decision table | Positive | needs_client_input | BR-40-4 p.40; BR-40-13 p.40; BR-44-1 p.44 | 1 | Purchase/Capture | [TD-TC-009116.json](test_data/TD-TC-009116.json) |
| TC-009117 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with  | Decision table | Positive | needs_client_input | BR-590-3 p.590; BR-594-4 p.594; p.511 | 1 | Purchase/Capture | [TD-TC-009117.json](test_data/TD-TC-009117.json) |
| TC-009118 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with  | Decision table | Positive | needs_client_input | BR-590-3 p.590; BR-594-4 p.594; p.511 | 1 | Purchase/Capture | [TD-TC-009118.json](test_data/TD-TC-009118.json) |
| TC-009119 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture, then | Valid flow | Positive | needs_client_input | p.546; p.546; BR-84-9 p.84 | 1 | Purchase/Capture | [TD-TC-009119.step1.purchase.json](test_data/TD-TC-009119.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-009119.step2.reversal.json](test_data/TD-TC-009119.step2.reversal.json) |
| TC-009120 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture (no r | Valid flow | Positive | needs_client_input | p.546; p.39; BR-40-9 p.40 | 1 | Purchase/Capture | [TD-TC-009120.step1.purchase.json](test_data/TD-TC-009120.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009120.step2.timeout-reversal.json](test_data/TD-TC-009120.step2.timeout-reversal.json) |
| TC-009121 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture, then | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Purchase/Capture | [TD-TC-009121.step1.purchase.json](test_data/TD-TC-009121.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-009121.step2.void.json](test_data/TD-TC-009121.step2.void.json) |
| TC-009122 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture, then | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Purchase/Capture | [TD-TC-009122.step1.purchase.json](test_data/TD-TC-009122.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009122.step2.split-tender.json](test_data/TD-TC-009122.step2.split-tender.json) |
| TC-009123 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture (no r | Invalid state transition | Negative | needs_client_input | p.546; BR-40-13 p.40; BR-39-1 p.39 | 1 | Purchase/Capture | [TD-TC-009123.step1.purchase.json](test_data/TD-TC-009123.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009123.step2.timeout-reversal.json](test_data/TD-TC-009123.step2.timeout-reversal.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009123.step3.timeout-reversal.json](test_data/TD-TC-009123.step3.timeout-reversal.json) |
| TC-009124 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture (lost | Invalid state transition | Negative | needs_client_input | p.546; BR-40-13 p.40; p.511 | 1 | Purchase/Capture | [TD-TC-009124.step1.purchase.json](test_data/TD-TC-009124.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009124.step2.timeout-reversal.json](test_data/TD-TC-009124.step2.timeout-reversal.json) |
| TC-009125 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture (late | Fault / recovery | Positive | needs_client_input | BR-43-3 p.43; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-009125.step1.purchase.json](test_data/TD-TC-009125.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009125.step2.timeout-reversal.json](test_data/TD-TC-009125.step2.timeout-reversal.json) |
| TC-009126 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture (late | Fault / recovery | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Purchase/Capture | [TD-TC-009126.step1.purchase.json](test_data/TD-TC-009126.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009126.step2.timeout-reversal.json](test_data/TD-TC-009126.step2.timeout-reversal.json) |
| TC-009127 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture (no r | Fault / recovery | Positive | needs_client_input | BR-39-1 p.39; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-009127.step1.purchase.json](test_data/TD-TC-009127.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009127.step2.timeout-reversal.json](test_data/TD-TC-009127.step2.timeout-reversal.json) |
| TC-009128 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture (no r | Idempotency / duplicate / retry | Positive | needs_client_input | BR-47-1 p.47; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-009128.step1.purchase.json](test_data/TD-TC-009128.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009128.step2.timeout-reversal.json](test_data/TD-TC-009128.step2.timeout-reversal.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009128.step3.timeout-reversal.json](test_data/TD-TC-009128.step3.timeout-reversal.json) |
|  |  |  |  |  | 4 | Time-out Reversal | [TD-TC-009128.step4.timeout-reversal.json](test_data/TD-TC-009128.step4.timeout-reversal.json) |
| TC-009129 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture, then | Running total / state | Positive | requires_review | p.546; p.546; BR-181-1 p.181 | 1 | Purchase/Capture | [TD-TC-009129.step1.purchase.json](test_data/TD-TC-009129.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-009129.step2.reversal.json](test_data/TD-TC-009129.step2.reversal.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009129.step3.totals.json](test_data/TD-TC-009129.step3.totals.json) |
| TC-009130 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture, then | Running total / state | Positive | requires_review | p.545; BR-181-1 p.181; BR-183-1 p.183 | 1 | Purchase/Capture | [TD-TC-009130.step1.purchase.json](test_data/TD-TC-009130.step1.purchase.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-009130.step2.totals.json](test_data/TD-TC-009130.step2.totals.json) |
| TC-009131 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture (Real | Response / oracle check | Positive | needs_client_input | BR-315-6 p.315; BR-317-5 p.317; BR-317-9 p.317 | 1 | Purchase/Capture | [TD-TC-009131.json](test_data/TD-TC-009131.json) |
| TC-009132 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture (Tran | Response / oracle check | Positive | needs_client_input | BR-713-9 p.713; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-009132.json](test_data/TD-TC-009132.json) |
| TC-009134 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture (card | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009134.json](test_data/TD-TC-009134.json) |
| TC-009135 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture sendi | Response / oracle check | Positive | needs_client_input | BR-664-4 p.664; BR-545-5 p.545; BR-663-1 p.663 | 1 | Purchase/Capture | [TD-TC-009135.json](test_data/TD-TC-009135.json) |
| TC-009136 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture sendi | Response / oracle check | Positive | needs_client_input | BR-ATL105-TRANSARMOR-52-3 p.52; BR-240-1 p.240; BR-252-3 p.252 | 1 | Purchase/Capture | [TD-TC-009136.json](test_data/TD-TC-009136.json) |
| TC-009137 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with  | Response / oracle check | Positive | needs_client_input | p.648; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-009137.json](test_data/TD-TC-009137.json) |
| TC-009138 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with  | Response / oracle check | Positive | needs_client_input | p.648; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-009138.json](test_data/TD-TC-009138.json) |

### SC-ATL105-93D7F6A8 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip @ General Retail · attended POS
- Status: valid; context status: general; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-008853 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → appro | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-008853.json](test_data/TD-TC-008853.json) |
| TC-008854 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Po | Happy path | Positive | needs_client_input | p.555; BR-153-1 p.153; BR-555-3 p.555 | 1 | Purchase/Capture | [TD-TC-008854.json](test_data/TD-TC-008854.json) |
| TC-008855 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cu | Happy path | Positive | needs_client_input | p.555; BR-572-3 p.572; p.511 | 1 | Purchase/Capture | [TD-TC-008855.json](test_data/TD-TC-008855.json) |
| TC-008856 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Us | Happy path | Positive | needs_client_input | p.559; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-008856.json](test_data/TD-TC-008856.json) |
| TC-008857 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Ca | Happy path | Positive | needs_client_input | p.562; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-008857.json](test_data/TD-TC-008857.json) |
| TC-008858 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Po | Happy path | Positive | needs_client_input | p.569; BR-569-1 p.569; p.511 | 1 | Purchase/Capture | [TD-TC-008858.json](test_data/TD-TC-008858.json) |
| TC-008859 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fr | Happy path | Positive | needs_client_input | p.583; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-008859.json](test_data/TD-TC-008859.json) |
| TC-008860 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fi | Happy path | Positive | needs_client_input | p.583; BR-583-1 p.583; BR-583-2 p.583 | 1 | Purchase/Capture | [TD-TC-008860.json](test_data/TD-TC-008860.json) |
| TC-008861 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Co | Happy path | Positive | needs_client_input | p.583; BR-583-3 p.583; p.511 | 1 | Purchase/Capture | [TD-TC-008861.json](test_data/TD-TC-008861.json) |
| TC-008862 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Ca | Happy path | Positive | needs_client_input | p.511; p.83; p.160 | 1 | Purchase/Capture | [TD-TC-008862.json](test_data/TD-TC-008862.json) |
| TC-008863 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Re | Happy path | Positive | needs_client_input | p.613; BR-614-4 p.614; BR-614-8 p.614 | 1 | Purchase/Capture | [TD-TC-008863.json](test_data/TD-TC-008863.json) |
| TC-008864 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the | Alternate path | Positive | requires_review | BR-577-1 p.577; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-008864.json](test_data/TD-TC-008864.json) |
| TC-008865 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the | Alternate path | Positive | requires_review | BR-577-2 p.577; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-008865.json](test_data/TD-TC-008865.json) |
| TC-008866 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the | Alternate path | Positive | requires_review | BR-597-1 p.597; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-008866.json](test_data/TD-TC-008866.json) |
| TC-008867 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then P | Single rule broken | Negative | needs_client_input | p.546; p.546; p.84 | 1 | Purchase/Capture | [TD-TC-008867.step1.purchase.json](test_data/TD-TC-008867.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-008867.step2.reversal.json](test_data/TD-TC-008867.step2.reversal.json) |
| TC-008868 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then P | Single rule broken | Negative | needs_client_input | p.546; p.546; p.511 | 1 | Purchase/Capture | [TD-TC-008868.step1.purchase.json](test_data/TD-TC-008868.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-008868.step2.reversal.json](test_data/TD-TC-008868.step2.reversal.json) |
| TC-008869 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no res | Single rule broken | Negative | needs_client_input | p.546; p.39; p.40 | 1 | Purchase/Capture | [TD-TC-008869.step1.purchase.json](test_data/TD-TC-008869.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-008869.step2.timeout-reversal.json](test_data/TD-TC-008869.step2.timeout-reversal.json) |
| TC-008870 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no res | Single rule broken | Negative | needs_client_input | p.546; p.39; p.40 | 1 | Purchase/Capture | [TD-TC-008870.step1.purchase.json](test_data/TD-TC-008870.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-008870.step2.timeout-reversal.json](test_data/TD-TC-008870.step2.timeout-reversal.json) |
| TC-008871 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with co | Decision table | Positive | needs_client_input | BR-53-2 p.53; BR-56-8 p.56; BR-365-5 p.365 | 1 | Purchase/Capture | [TD-TC-008871.json](test_data/TD-TC-008871.json) |
| TC-008872 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cv | Decision table | Positive | needs_client_input | BR-FISERV-EMV-GUIDE-49-2 p.49; BR-FISERV-EMV-GUIDE-50-2 p.50; BR-FISERV-EMV-GUIDE-50-3 p.50 | 1 | Purchase/Capture | [TD-TC-008872.json](test_data/TD-TC-008872.json) |
| TC-008873 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with in | Decision table | Positive | needs_client_input | BR-40-4 p.40; BR-40-13 p.40; BR-44-1 p.44 | 1 | Purchase/Capture | [TD-TC-008873.json](test_data/TD-TC-008873.json) |
| TC-008874 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then P | Valid flow | Positive | needs_client_input | p.546; p.546; BR-84-9 p.84 | 1 | Purchase/Capture | [TD-TC-008874.step1.purchase.json](test_data/TD-TC-008874.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-008874.step2.reversal.json](test_data/TD-TC-008874.step2.reversal.json) |
| TC-008875 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no res | Valid flow | Positive | needs_client_input | p.546; p.39; BR-40-9 p.40 | 1 | Purchase/Capture | [TD-TC-008875.step1.purchase.json](test_data/TD-TC-008875.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-008875.step2.timeout-reversal.json](test_data/TD-TC-008875.step2.timeout-reversal.json) |
| TC-008876 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then P | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Purchase/Capture | [TD-TC-008876.step1.purchase.json](test_data/TD-TC-008876.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-008876.step2.void.json](test_data/TD-TC-008876.step2.void.json) |
| TC-008877 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then P | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Purchase/Capture | [TD-TC-008877.step1.purchase.json](test_data/TD-TC-008877.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-008877.step2.split-tender.json](test_data/TD-TC-008877.step2.split-tender.json) |
| TC-008878 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no res | Invalid state transition | Negative | needs_client_input | p.546; BR-40-13 p.40; BR-39-1 p.39 | 1 | Purchase/Capture | [TD-TC-008878.step1.purchase.json](test_data/TD-TC-008878.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-008878.step2.timeout-reversal.json](test_data/TD-TC-008878.step2.timeout-reversal.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-008878.step3.timeout-reversal.json](test_data/TD-TC-008878.step3.timeout-reversal.json) |
| TC-008879 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (lost_b | Invalid state transition | Negative | needs_client_input | p.546; BR-40-13 p.40; p.511 | 1 | Purchase/Capture | [TD-TC-008879.step1.purchase.json](test_data/TD-TC-008879.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-008879.step2.timeout-reversal.json](test_data/TD-TC-008879.step2.timeout-reversal.json) |
| TC-008880 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (late_r | Fault / recovery | Positive | needs_client_input | BR-43-3 p.43; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-008880.step1.purchase.json](test_data/TD-TC-008880.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-008880.step2.timeout-reversal.json](test_data/TD-TC-008880.step2.timeout-reversal.json) |
| TC-008881 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (late_r | Fault / recovery | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Purchase/Capture | [TD-TC-008881.step1.purchase.json](test_data/TD-TC-008881.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-008881.step2.timeout-reversal.json](test_data/TD-TC-008881.step2.timeout-reversal.json) |
| TC-008882 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no res | Fault / recovery | Positive | needs_client_input | BR-39-1 p.39; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-008882.step1.purchase.json](test_data/TD-TC-008882.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-008882.step2.timeout-reversal.json](test_data/TD-TC-008882.step2.timeout-reversal.json) |
| TC-008883 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no res | Idempotency / duplicate / retry | Positive | needs_client_input | BR-47-1 p.47; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-008883.step1.purchase.json](test_data/TD-TC-008883.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-008883.step2.timeout-reversal.json](test_data/TD-TC-008883.step2.timeout-reversal.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-008883.step3.timeout-reversal.json](test_data/TD-TC-008883.step3.timeout-reversal.json) |
|  |  |  |  |  | 4 | Time-out Reversal | [TD-TC-008883.step4.timeout-reversal.json](test_data/TD-TC-008883.step4.timeout-reversal.json) |
| TC-008884 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then P | Running total / state | Positive | requires_review | p.546; p.546; BR-181-1 p.181 | 1 | Purchase/Capture | [TD-TC-008884.step1.purchase.json](test_data/TD-TC-008884.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-008884.step2.reversal.json](test_data/TD-TC-008884.step2.reversal.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-008884.step3.totals.json](test_data/TD-TC-008884.step3.totals.json) |
| TC-008885 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then T | Running total / state | Positive | requires_review | p.545; BR-181-1 p.181; BR-183-1 p.183 | 1 | Purchase/Capture | [TD-TC-008885.step1.purchase.json](test_data/TD-TC-008885.step1.purchase.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-008885.step2.totals.json](test_data/TD-TC-008885.step2.totals.json) |
| TC-008886 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture on a PO | Interaction (pairwise) | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-FISERV-EMV-GUIDE-50-5 p.50 | 1 | Purchase/Capture | [TD-TC-008886.json](test_data/TD-TC-008886.json) |
| TC-008887 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Re | Response / oracle check | Positive | needs_client_input | BR-209-3 p.209; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-008887.json](test_data/TD-TC-008887.json) |
| TC-008888 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Re | Response / oracle check | Positive | needs_client_input | BR-FISERV-EMV-GUIDE-55-1 p.55; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-008888.json](test_data/TD-TC-008888.json) |
| TC-008889 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Re | Response / oracle check | Positive | needs_client_input | BR-FISERV-EMV-GUIDE-58-8 p.58; BR-FISERV-EMV-GUIDE-63-4 p.63; BR-FISERV-EMV-GUIDE-176-4 p.176 | 1 | Purchase/Capture | [TD-TC-008889.json](test_data/TD-TC-008889.json) |
| TC-008890 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (Real T | Response / oracle check | Positive | needs_client_input | BR-315-6 p.315; BR-317-5 p.317; BR-317-9 p.317 | 1 | Purchase/Capture | [TD-TC-008890.json](test_data/TD-TC-008890.json) |
| TC-008891 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (Transa | Response / oracle check | Positive | needs_client_input | BR-94-5 p.94; BR-607-3 p.607; p.511 | 1 | Purchase/Capture | [TD-TC-008891.json](test_data/TD-TC-008891.json) |
| TC-008892 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card i | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-008892.json](test_data/TD-TC-008892.json) |
| TC-008893 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending | Response / oracle check | Positive | needs_client_input | BR-664-4 p.664; BR-545-5 p.545; BR-663-1 p.663 | 1 | Purchase/Capture | [TD-TC-008893.json](test_data/TD-TC-008893.json) |
| TC-008894 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending | Response / oracle check | Positive | needs_client_input | BR-ATL105-TRANSARMOR-52-3 p.52; BR-240-1 p.240; BR-252-3 p.252 | 1 | Purchase/Capture | [TD-TC-008894.json](test_data/TD-TC-008894.json) |
| TC-008895 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with AV | Response / oracle check | Positive | needs_client_input | p.643; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-008895.json](test_data/TD-TC-008895.json) |
| TC-009727 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Req | Single rule broken | Negative | needs_client_input | BR-FISERV-EMV-GUIDE-77-5 p.77; BR-FISERV-EMV-GUIDE-96-4 p.96; BR-FISERV-EMV-GUIDE-37-1 p.37 | 1 |  | [TD-TC-009727.json](test_data/TD-TC-009727.json) |
| TC-009729 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Variabl | Single rule broken | Negative | needs_client_input | BR-145-2 p.145; BR-148-1 p.148; BR-152-1 p.152 | 1 |  | [TD-TC-009729.json](test_data/TD-TC-009729.json) |
| TC-009732 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Chi | Single rule broken | Negative | needs_client_input | BR-FISERV-EMV-GUIDE-80-1 p.80; p.478 | 1 |  | [TD-TC-009732.json](test_data/TD-TC-009732.json) |

### SC-ATL105-7C23049D - BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip @ General Retail · unattended CAT
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-EA8371EB - BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip @ Hospitality · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009522 BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS EMV Contact Chip Purchase/Capture  | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009522.json](test_data/TD-TC-009522.json) |
| TC-009523 BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS EMV Contact Chip Purchase/Capture  | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009523.json](test_data/TD-TC-009523.json) |

### SC-ATL105-78392C52 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip @ Hospitality · unattended CAT
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-B063BCE3 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip @ Merchant category 5542 (Automated Fuel Dispensers) · unattended CAT
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009679 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT EMV Contact Chip Purchase/Capture → a | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009679.json](test_data/TD-TC-009679.json) |
| TC-009680 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT EMV Contact Chip Purchase/Capture wit | Happy path | Positive | needs_client_input | p.583; BR-583-1 p.583; BR-583-2 p.583 | 1 | Purchase/Capture | [TD-TC-009680.json](test_data/TD-TC-009680.json) |
| TC-009681 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT EMV Contact Chip Purchase/Capture (no | Valid flow | Positive | needs_client_input | p.546; p.39; BR-40-9 p.40 | 1 | Purchase/Capture | [TD-TC-009681.step1.purchase.json](test_data/TD-TC-009681.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009681.step2.timeout-reversal.json](test_data/TD-TC-009681.step2.timeout-reversal.json) |
| TC-009682 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT EMV Contact Chip Purchase/Capture (no | Invalid state transition | Negative | needs_client_input | p.546; BR-40-13 p.40; BR-39-1 p.39 | 1 | Purchase/Capture | [TD-TC-009682.step1.purchase.json](test_data/TD-TC-009682.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009682.step2.timeout-reversal.json](test_data/TD-TC-009682.step2.timeout-reversal.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009682.step3.timeout-reversal.json](test_data/TD-TC-009682.step3.timeout-reversal.json) |
| TC-009683 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT EMV Contact Chip Purchase/Capture (lo | Invalid state transition | Negative | needs_client_input | p.546; BR-40-13 p.40; p.511 | 1 | Purchase/Capture | [TD-TC-009683.step1.purchase.json](test_data/TD-TC-009683.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009683.step2.timeout-reversal.json](test_data/TD-TC-009683.step2.timeout-reversal.json) |
| TC-009684 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT EMV Contact Chip Purchase/Capture on  | Interaction (pairwise) | Positive | needs_client_input | p.545; BR-83-2 p.83; p.511 | 1 | Purchase/Capture | [TD-TC-009684.json](test_data/TD-TC-009684.json) |

### SC-ATL105-5BF8E494 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip @ Merchant category 6051 (cryptocurrency purchase) · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009703 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 6051 POS EMV Contact Chip Purchase/Capture → a | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009703.json](test_data/TD-TC-009703.json) |

### SC-ATL105-1768C7CF - BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip @ Merchant category 6211 (high risk security) · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009710 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 6211 POS EMV Contact Chip Purchase/Capture → a | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009710.json](test_data/TD-TC-009710.json) |

### SC-ATL105-B5496FB5 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip @ Petroleum · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009550 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture →  | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009550.json](test_data/TD-TC-009550.json) |
| TC-009551 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture, t | Invalid state transition | Negative | needs_client_input | p.546; BR-BUYPASS-PIPS-30-3 p.30; p.511 | 1 | Purchase/Capture | [TD-TC-009551.step1.purchase.json](test_data/TD-TC-009551.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-009551.step2.reversal.json](test_data/TD-TC-009551.step2.reversal.json) |
|  |  |  |  |  | 3 | Purchase Reversal | [TD-TC-009551.step3.reversal.json](test_data/TD-TC-009551.step3.reversal.json) |
| TC-009552 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture (E | Response / oracle check | Positive | needs_client_input | BR-FISERV-EMV-GUIDE-58-8 p.58; BR-FISERV-EMV-GUIDE-63-4 p.63; BR-FISERV-EMV-GUIDE-176-4 p.176 | 1 | Purchase/Capture | [TD-TC-009552.json](test_data/TD-TC-009552.json) |
| TC-009553 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture (c | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009553.json](test_data/TD-TC-009553.json) |

### SC-ATL105-BF3D1777 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip @ Petroleum · unattended CAT (fuel machine)
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009594 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture →  | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009594.json](test_data/TD-TC-009594.json) |
| TC-009595 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture (n | Valid flow | Positive | needs_client_input | p.546; p.39; BR-40-9 p.40 | 1 | Purchase/Capture | [TD-TC-009595.step1.purchase.json](test_data/TD-TC-009595.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009595.step2.timeout-reversal.json](test_data/TD-TC-009595.step2.timeout-reversal.json) |
| TC-009596 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture (n | Invalid state transition | Negative | needs_client_input | p.546; BR-40-13 p.40; BR-39-1 p.39 | 1 | Purchase/Capture | [TD-TC-009596.step1.purchase.json](test_data/TD-TC-009596.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009596.step2.timeout-reversal.json](test_data/TD-TC-009596.step2.timeout-reversal.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009596.step3.timeout-reversal.json](test_data/TD-TC-009596.step3.timeout-reversal.json) |
| TC-009597 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture (l | Invalid state transition | Negative | needs_client_input | p.546; BR-40-13 p.40; p.511 | 1 | Purchase/Capture | [TD-TC-009597.step1.purchase.json](test_data/TD-TC-009597.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009597.step2.timeout-reversal.json](test_data/TD-TC-009597.step2.timeout-reversal.json) |
| TC-009598 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture (E | Response / oracle check | Positive | needs_client_input | BR-FISERV-EMV-GUIDE-58-8 p.58; BR-FISERV-EMV-GUIDE-63-4 p.63; BR-FISERV-EMV-GUIDE-176-4 p.176 | 1 | Purchase/Capture | [TD-TC-009598.json](test_data/TD-TC-009598.json) |
| TC-009599 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture (c | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009599.json](test_data/TD-TC-009599.json) |
| TC-009722 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture Pr | Single rule broken | Negative | needs_client_input | BR-BUYPASS-PIPS-25-1 p.25; p.399 | 1 |  | [TD-TC-009722.json](test_data/TD-TC-009722.json) |

### SC-ATL105-05C50700 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip @ Supermarket · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-FCAA3088 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip @ Supermarket · unattended CAT
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-126ED70B - BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip @ Utilities · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-940C9AA2 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip @ Utilities · unattended CAT
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-A21F371F - BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip @ General Retail · attended POS
- Status: valid; context status: general; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-008896 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → a | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-008896.json](test_data/TD-TC-008896.json) |
| TC-008897 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture wit | Happy path | Positive | needs_client_input | p.555; BR-153-1 p.153; BR-555-3 p.555 | 1 | Purchase/Capture | [TD-TC-008897.json](test_data/TD-TC-008897.json) |
| TC-008898 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture wit | Happy path | Positive | needs_client_input | p.555; BR-572-3 p.572; p.511 | 1 | Purchase/Capture | [TD-TC-008898.json](test_data/TD-TC-008898.json) |
| TC-008899 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture wit | Happy path | Positive | needs_client_input | p.559; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-008899.json](test_data/TD-TC-008899.json) |
| TC-008900 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture wit | Happy path | Positive | needs_client_input | p.562; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-008900.json](test_data/TD-TC-008900.json) |
| TC-008901 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture wit | Happy path | Positive | needs_client_input | p.569; BR-569-1 p.569; p.511 | 1 | Purchase/Capture | [TD-TC-008901.json](test_data/TD-TC-008901.json) |
| TC-008902 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture wit | Happy path | Positive | needs_client_input | p.583; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-008902.json](test_data/TD-TC-008902.json) |
| TC-008903 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture wit | Happy path | Positive | needs_client_input | p.583; BR-583-1 p.583; BR-583-2 p.583 | 1 | Purchase/Capture | [TD-TC-008903.json](test_data/TD-TC-008903.json) |
| TC-008904 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture wit | Happy path | Positive | needs_client_input | p.583; BR-583-3 p.583; p.511 | 1 | Purchase/Capture | [TD-TC-008904.json](test_data/TD-TC-008904.json) |
| TC-008905 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture wit | Happy path | Positive | needs_client_input | p.511; p.83; p.160 | 1 | Purchase/Capture | [TD-TC-008905.json](test_data/TD-TC-008905.json) |
| TC-008906 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture wit | Happy path | Positive | needs_client_input | p.613; BR-614-4 p.614; BR-614-8 p.614 | 1 | Purchase/Capture | [TD-TC-008906.json](test_data/TD-TC-008906.json) |
| TC-008907 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via | Alternate path | Positive | requires_review | BR-577-1 p.577; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-008907.json](test_data/TD-TC-008907.json) |
| TC-008908 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via | Alternate path | Positive | requires_review | BR-577-2 p.577; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-008908.json](test_data/TD-TC-008908.json) |
| TC-008909 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via | Alternate path | Positive | requires_review | BR-597-1 p.597; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-008909.json](test_data/TD-TC-008909.json) |
| TC-008910 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, th | Single rule broken | Negative | needs_client_input | p.546; p.546; p.84 | 1 | Purchase/Capture | [TD-TC-008910.step1.purchase.json](test_data/TD-TC-008910.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-008910.step2.reversal.json](test_data/TD-TC-008910.step2.reversal.json) |
| TC-008911 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, th | Single rule broken | Negative | needs_client_input | p.546; p.546; p.511 | 1 | Purchase/Capture | [TD-TC-008911.step1.purchase.json](test_data/TD-TC-008911.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-008911.step2.reversal.json](test_data/TD-TC-008911.step2.reversal.json) |
| TC-008912 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no | Single rule broken | Negative | needs_client_input | p.546; p.39; p.40 | 1 | Purchase/Capture | [TD-TC-008912.step1.purchase.json](test_data/TD-TC-008912.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-008912.step2.timeout-reversal.json](test_data/TD-TC-008912.step2.timeout-reversal.json) |
| TC-008913 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no | Single rule broken | Negative | needs_client_input | p.546; p.39; p.40 | 1 | Purchase/Capture | [TD-TC-008913.step1.purchase.json](test_data/TD-TC-008913.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-008913.step2.timeout-reversal.json](test_data/TD-TC-008913.step2.timeout-reversal.json) |
| TC-008914 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture wit | Decision table | Positive | needs_client_input | BR-53-2 p.53; BR-56-8 p.56; BR-365-5 p.365 | 1 | Purchase/Capture | [TD-TC-008914.json](test_data/TD-TC-008914.json) |
| TC-008915 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture wit | Decision table | Positive | needs_client_input | BR-FISERV-EMV-GUIDE-49-2 p.49; BR-FISERV-EMV-GUIDE-50-2 p.50; BR-FISERV-EMV-GUIDE-50-3 p.50 | 1 | Purchase/Capture | [TD-TC-008915.json](test_data/TD-TC-008915.json) |
| TC-008916 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture wit | Decision table | Positive | needs_client_input | BR-FISERV-EMV-GUIDE-50-5 p.50; BR-FISERV-EMV-GUIDE-87-2 p.87; BR-FISERV-EMV-GUIDE-152-5 p.152 | 1 | Purchase/Capture | [TD-TC-008916.json](test_data/TD-TC-008916.json) |
| TC-008917 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture wit | Decision table | Positive | needs_client_input | BR-40-4 p.40; BR-40-13 p.40; BR-44-1 p.44 | 1 | Purchase/Capture | [TD-TC-008917.json](test_data/TD-TC-008917.json) |
| TC-008918 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, th | Valid flow | Positive | needs_client_input | p.546; p.546; BR-84-9 p.84 | 1 | Purchase/Capture | [TD-TC-008918.step1.purchase.json](test_data/TD-TC-008918.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-008918.step2.reversal.json](test_data/TD-TC-008918.step2.reversal.json) |
| TC-008919 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no | Valid flow | Positive | needs_client_input | p.546; p.39; BR-40-9 p.40 | 1 | Purchase/Capture | [TD-TC-008919.step1.purchase.json](test_data/TD-TC-008919.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-008919.step2.timeout-reversal.json](test_data/TD-TC-008919.step2.timeout-reversal.json) |
| TC-008920 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, th | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Purchase/Capture | [TD-TC-008920.step1.purchase.json](test_data/TD-TC-008920.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-008920.step2.void.json](test_data/TD-TC-008920.step2.void.json) |
| TC-008921 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, th | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Purchase/Capture | [TD-TC-008921.step1.purchase.json](test_data/TD-TC-008921.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-008921.step2.split-tender.json](test_data/TD-TC-008921.step2.split-tender.json) |
| TC-008922 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no | Invalid state transition | Negative | needs_client_input | p.546; BR-40-13 p.40; BR-39-1 p.39 | 1 | Purchase/Capture | [TD-TC-008922.step1.purchase.json](test_data/TD-TC-008922.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-008922.step2.timeout-reversal.json](test_data/TD-TC-008922.step2.timeout-reversal.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-008922.step3.timeout-reversal.json](test_data/TD-TC-008922.step3.timeout-reversal.json) |
| TC-008923 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (lo | Invalid state transition | Negative | needs_client_input | p.546; BR-40-13 p.40; p.511 | 1 | Purchase/Capture | [TD-TC-008923.step1.purchase.json](test_data/TD-TC-008923.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-008923.step2.timeout-reversal.json](test_data/TD-TC-008923.step2.timeout-reversal.json) |
| TC-008924 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (la | Fault / recovery | Positive | needs_client_input | BR-43-3 p.43; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-008924.step1.purchase.json](test_data/TD-TC-008924.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-008924.step2.timeout-reversal.json](test_data/TD-TC-008924.step2.timeout-reversal.json) |
| TC-008925 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (la | Fault / recovery | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Purchase/Capture | [TD-TC-008925.step1.purchase.json](test_data/TD-TC-008925.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-008925.step2.timeout-reversal.json](test_data/TD-TC-008925.step2.timeout-reversal.json) |
| TC-008926 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no | Fault / recovery | Positive | needs_client_input | BR-39-1 p.39; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-008926.step1.purchase.json](test_data/TD-TC-008926.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-008926.step2.timeout-reversal.json](test_data/TD-TC-008926.step2.timeout-reversal.json) |
| TC-008927 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no | Idempotency / duplicate / retry | Positive | needs_client_input | BR-47-1 p.47; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-008927.step1.purchase.json](test_data/TD-TC-008927.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-008927.step2.timeout-reversal.json](test_data/TD-TC-008927.step2.timeout-reversal.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-008927.step3.timeout-reversal.json](test_data/TD-TC-008927.step3.timeout-reversal.json) |
|  |  |  |  |  | 4 | Time-out Reversal | [TD-TC-008927.step4.timeout-reversal.json](test_data/TD-TC-008927.step4.timeout-reversal.json) |
| TC-008928 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, th | Running total / state | Positive | requires_review | p.546; p.546; BR-181-1 p.181 | 1 | Purchase/Capture | [TD-TC-008928.step1.purchase.json](test_data/TD-TC-008928.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-008928.step2.reversal.json](test_data/TD-TC-008928.step2.reversal.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-008928.step3.totals.json](test_data/TD-TC-008928.step3.totals.json) |
| TC-008929 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, th | Running total / state | Positive | requires_review | p.545; BR-181-1 p.181; BR-183-1 p.183 | 1 | Purchase/Capture | [TD-TC-008929.step1.purchase.json](test_data/TD-TC-008929.step1.purchase.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-008929.step2.totals.json](test_data/TD-TC-008929.step2.totals.json) |
| TC-008930 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EM | Response / oracle check | Positive | needs_client_input | BR-FISERV-EMV-GUIDE-55-1 p.55; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-008930.json](test_data/TD-TC-008930.json) |
| TC-008931 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EM | Response / oracle check | Positive | needs_client_input | BR-FISERV-EMV-GUIDE-58-8 p.58; BR-FISERV-EMV-GUIDE-63-4 p.63; BR-FISERV-EMV-GUIDE-176-4 p.176 | 1 | Purchase/Capture | [TD-TC-008931.json](test_data/TD-TC-008931.json) |
| TC-008932 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (Re | Response / oracle check | Positive | needs_client_input | BR-315-6 p.315; BR-317-5 p.317; BR-317-9 p.317 | 1 | Purchase/Capture | [TD-TC-008932.json](test_data/TD-TC-008932.json) |
| TC-008933 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (Tr | Response / oracle check | Positive | needs_client_input | BR-94-5 p.94; BR-607-3 p.607; p.511 | 1 | Purchase/Capture | [TD-TC-008933.json](test_data/TD-TC-008933.json) |
| TC-008934 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (ca | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-008934.json](test_data/TD-TC-008934.json) |
| TC-008935 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture sen | Response / oracle check | Positive | needs_client_input | BR-664-4 p.664; BR-545-5 p.545; BR-663-1 p.663 | 1 | Purchase/Capture | [TD-TC-008935.json](test_data/TD-TC-008935.json) |
| TC-008936 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture sen | Response / oracle check | Positive | needs_client_input | BR-ATL105-TRANSARMOR-52-3 p.52; BR-240-1 p.240; BR-252-3 p.252 | 1 | Purchase/Capture | [TD-TC-008936.json](test_data/TD-TC-008936.json) |
| TC-008937 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture wit | Response / oracle check | Positive | needs_client_input | p.643; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-008937.json](test_data/TD-TC-008937.json) |
| TC-009728 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture CA  | Single rule broken | Boundary | needs_client_input | BR-FISERV-EMV-GUIDE-94-4 p.94; p.476 | 1 |  | [TD-TC-009728.json](test_data/TD-TC-009728.json) |

### SC-ATL105-D75CF311 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip @ General Retail · unattended CAT
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-2B9A3CD9 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip @ Hospitality · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009524 BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS EMV Contactless Chip Purchase/Capt | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009524.json](test_data/TD-TC-009524.json) |
| TC-009525 BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS EMV Contactless Chip Purchase/Capt | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009525.json](test_data/TD-TC-009525.json) |

### SC-ATL105-948B2767 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip @ Hospitality · unattended CAT
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-87D1178C - BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip @ Merchant category 5542 (Automated Fuel Dispensers) · unattended CAT
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009685 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT EMV Contactless Chip Purchase/Capture | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009685.json](test_data/TD-TC-009685.json) |
| TC-009686 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT EMV Contactless Chip Purchase/Capture | Happy path | Positive | needs_client_input | p.583; BR-583-1 p.583; BR-583-2 p.583 | 1 | Purchase/Capture | [TD-TC-009686.json](test_data/TD-TC-009686.json) |
| TC-009687 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT EMV Contactless Chip Purchase/Capture | Valid flow | Positive | needs_client_input | p.546; p.39; BR-40-9 p.40 | 1 | Purchase/Capture | [TD-TC-009687.step1.purchase.json](test_data/TD-TC-009687.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009687.step2.timeout-reversal.json](test_data/TD-TC-009687.step2.timeout-reversal.json) |
| TC-009688 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT EMV Contactless Chip Purchase/Capture | Invalid state transition | Negative | needs_client_input | p.546; BR-40-13 p.40; BR-39-1 p.39 | 1 | Purchase/Capture | [TD-TC-009688.step1.purchase.json](test_data/TD-TC-009688.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009688.step2.timeout-reversal.json](test_data/TD-TC-009688.step2.timeout-reversal.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009688.step3.timeout-reversal.json](test_data/TD-TC-009688.step3.timeout-reversal.json) |
| TC-009689 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT EMV Contactless Chip Purchase/Capture | Invalid state transition | Negative | needs_client_input | p.546; BR-40-13 p.40; p.511 | 1 | Purchase/Capture | [TD-TC-009689.step1.purchase.json](test_data/TD-TC-009689.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009689.step2.timeout-reversal.json](test_data/TD-TC-009689.step2.timeout-reversal.json) |
| TC-009690 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT EMV Contactless Chip Purchase/Capture | Interaction (pairwise) | Positive | needs_client_input | p.545; BR-83-2 p.83; p.511 | 1 | Purchase/Capture | [TD-TC-009690.json](test_data/TD-TC-009690.json) |

### SC-ATL105-A94BEA8D - BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip @ Merchant category 6051 (cryptocurrency purchase) · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009704 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 6051 POS EMV Contactless Chip Purchase/Capture | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009704.json](test_data/TD-TC-009704.json) |

### SC-ATL105-881273CB - BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip @ Merchant category 6211 (high risk security) · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009711 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 6211 POS EMV Contactless Chip Purchase/Capture | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009711.json](test_data/TD-TC-009711.json) |

### SC-ATL105-B4E6A1C1 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip @ Petroleum · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009554 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS EMV Contactless Chip Purchase/Captur | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009554.json](test_data/TD-TC-009554.json) |
| TC-009555 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS EMV Contactless Chip Purchase/Captur | Invalid state transition | Negative | needs_client_input | p.546; BR-BUYPASS-PIPS-30-3 p.30; p.511 | 1 | Purchase/Capture | [TD-TC-009555.step1.purchase.json](test_data/TD-TC-009555.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-009555.step2.reversal.json](test_data/TD-TC-009555.step2.reversal.json) |
|  |  |  |  |  | 3 | Purchase Reversal | [TD-TC-009555.step3.reversal.json](test_data/TD-TC-009555.step3.reversal.json) |
| TC-009556 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS EMV Contactless Chip Purchase/Captur | Response / oracle check | Positive | needs_client_input | BR-FISERV-EMV-GUIDE-58-8 p.58; BR-FISERV-EMV-GUIDE-63-4 p.63; BR-FISERV-EMV-GUIDE-176-4 p.176 | 1 | Purchase/Capture | [TD-TC-009556.json](test_data/TD-TC-009556.json) |
| TC-009557 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS EMV Contactless Chip Purchase/Captur | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009557.json](test_data/TD-TC-009557.json) |

### SC-ATL105-D4408D33 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine)
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009600 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Captur | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009600.json](test_data/TD-TC-009600.json) |
| TC-009601 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Captur | Valid flow | Positive | needs_client_input | p.546; p.39; BR-40-9 p.40 | 1 | Purchase/Capture | [TD-TC-009601.step1.purchase.json](test_data/TD-TC-009601.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009601.step2.timeout-reversal.json](test_data/TD-TC-009601.step2.timeout-reversal.json) |
| TC-009602 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Captur | Invalid state transition | Negative | needs_client_input | p.546; BR-40-13 p.40; BR-39-1 p.39 | 1 | Purchase/Capture | [TD-TC-009602.step1.purchase.json](test_data/TD-TC-009602.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009602.step2.timeout-reversal.json](test_data/TD-TC-009602.step2.timeout-reversal.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009602.step3.timeout-reversal.json](test_data/TD-TC-009602.step3.timeout-reversal.json) |
| TC-009603 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Captur | Invalid state transition | Negative | needs_client_input | p.546; BR-40-13 p.40; p.511 | 1 | Purchase/Capture | [TD-TC-009603.step1.purchase.json](test_data/TD-TC-009603.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009603.step2.timeout-reversal.json](test_data/TD-TC-009603.step2.timeout-reversal.json) |
| TC-009604 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Captur | Response / oracle check | Positive | needs_client_input | BR-FISERV-EMV-GUIDE-58-8 p.58; BR-FISERV-EMV-GUIDE-63-4 p.63; BR-FISERV-EMV-GUIDE-176-4 p.176 | 1 | Purchase/Capture | [TD-TC-009604.json](test_data/TD-TC-009604.json) |
| TC-009605 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Captur | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009605.json](test_data/TD-TC-009605.json) |

### SC-ATL105-7A4D2913 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip @ Supermarket · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-AB57A844 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip @ Supermarket · unattended CAT
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-E6FF365F - BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip @ Utilities · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-3F1DD348 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip @ Utilities · unattended CAT
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-12BB9B38 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe @ General Retail · attended POS
- Status: valid; context status: general; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-008938 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Pu | Happy path | Positive | needs_client_input | p.511; p.83; p.81 | 1 | Purchase/Capture | [TD-TC-008938.step1.purchase.json](test_data/TD-TC-008938.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-008938.step2.reversal.json](test_data/TD-TC-008938.step2.reversal.json) |
| TC-008939 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Pu | Happy path | Positive | needs_client_input | p.567; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-008939.step1.purchase.json](test_data/TD-TC-008939.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-008939.step2.reversal.json](test_data/TD-TC-008939.step2.reversal.json) |
| TC-008940 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approv | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-008940.json](test_data/TD-TC-008940.json) |
| TC-008942 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cur | Happy path | Positive | needs_client_input | p.555; BR-572-3 p.572; p.511 | 1 | Purchase/Capture | [TD-TC-008942.json](test_data/TD-TC-008942.json) |
| TC-008943 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Use | Happy path | Positive | needs_client_input | p.559; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-008943.json](test_data/TD-TC-008943.json) |
| TC-008944 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Car | Happy path | Positive | needs_client_input | p.562; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-008944.json](test_data/TD-TC-008944.json) |
| TC-008946 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fra | Happy path | Positive | needs_client_input | p.583; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-008946.json](test_data/TD-TC-008946.json) |
| TC-008947 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cou | Happy path | Positive | needs_client_input | p.583; BR-583-3 p.583; p.511 | 1 | Purchase/Capture | [TD-TC-008947.json](test_data/TD-TC-008947.json) |
| TC-008948 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Car | Happy path | Positive | needs_client_input | p.511; p.83; p.81 | 1 | Purchase/Capture | [TD-TC-008948.json](test_data/TD-TC-008948.json) |
| TC-008949 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Rea | Happy path | Positive | needs_client_input | p.613; BR-614-4 p.614; BR-614-8 p.614 | 1 | Purchase/Capture | [TD-TC-008949.json](test_data/TD-TC-008949.json) |
| TC-008953 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Pu | Single rule broken | Negative | needs_client_input | p.546; p.546; p.84 | 1 | Purchase/Capture | [TD-TC-008953.step1.purchase.json](test_data/TD-TC-008953.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-008953.step2.reversal.json](test_data/TD-TC-008953.step2.reversal.json) |
| TC-008954 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Pu | Single rule broken | Negative | needs_client_input | p.546; p.546; p.511 | 1 | Purchase/Capture | [TD-TC-008954.step1.purchase.json](test_data/TD-TC-008954.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-008954.step2.reversal.json](test_data/TD-TC-008954.step2.reversal.json) |
| TC-008955 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no resp | Single rule broken | Negative | needs_client_input | p.546; p.39; p.40 | 1 | Purchase/Capture | [TD-TC-008955.step1.purchase.json](test_data/TD-TC-008955.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-008955.step2.timeout-reversal.json](test_data/TD-TC-008955.step2.timeout-reversal.json) |
| TC-008956 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no resp | Single rule broken | Negative | needs_client_input | p.546; p.39; p.40 | 1 | Purchase/Capture | [TD-TC-008956.step1.purchase.json](test_data/TD-TC-008956.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-008956.step2.timeout-reversal.json](test_data/TD-TC-008956.step2.timeout-reversal.json) |
| TC-008957 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cof | Decision table | Positive | needs_client_input | BR-53-2 p.53; BR-56-8 p.56; BR-365-5 p.365 | 1 | Purchase/Capture | [TD-TC-008957.json](test_data/TD-TC-008957.json) |
| TC-008959 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with inc | Decision table | Positive | needs_client_input | BR-40-4 p.40; BR-40-13 p.40; BR-44-1 p.44 | 1 | Purchase/Capture | [TD-TC-008959.json](test_data/TD-TC-008959.json) |
| TC-008960 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with tra | Decision table | Positive | blocked_verification | BR-81-3 p.81; BR-94-6 p.94; BR-95-3 p.95 | 1 | Purchase/Capture | [TD-TC-008960.json](test_data/TD-TC-008960.json) |
| TC-008961 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Pu | Valid flow | Positive | needs_client_input | p.546; p.546; BR-84-9 p.84 | 1 | Purchase/Capture | [TD-TC-008961.step1.purchase.json](test_data/TD-TC-008961.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-008961.step2.reversal.json](test_data/TD-TC-008961.step2.reversal.json) |
| TC-008962 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no resp | Valid flow | Positive | needs_client_input | p.546; p.39; BR-40-9 p.40 | 1 | Purchase/Capture | [TD-TC-008962.step1.purchase.json](test_data/TD-TC-008962.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-008962.step2.timeout-reversal.json](test_data/TD-TC-008962.step2.timeout-reversal.json) |
| TC-008963 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Pu | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Purchase/Capture | [TD-TC-008963.step1.purchase.json](test_data/TD-TC-008963.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-008963.step2.void.json](test_data/TD-TC-008963.step2.void.json) |
| TC-008964 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Pu | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Purchase/Capture | [TD-TC-008964.step1.purchase.json](test_data/TD-TC-008964.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-008964.step2.split-tender.json](test_data/TD-TC-008964.step2.split-tender.json) |
| TC-008965 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no resp | Invalid state transition | Negative | needs_client_input | p.546; BR-40-13 p.40; BR-39-1 p.39 | 1 | Purchase/Capture | [TD-TC-008965.step1.purchase.json](test_data/TD-TC-008965.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-008965.step2.timeout-reversal.json](test_data/TD-TC-008965.step2.timeout-reversal.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-008965.step3.timeout-reversal.json](test_data/TD-TC-008965.step3.timeout-reversal.json) |
| TC-008966 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_be | Invalid state transition | Negative | needs_client_input | p.546; BR-40-13 p.40; p.511 | 1 | Purchase/Capture | [TD-TC-008966.step1.purchase.json](test_data/TD-TC-008966.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-008966.step2.timeout-reversal.json](test_data/TD-TC-008966.step2.timeout-reversal.json) |
| TC-008967 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_re | Fault / recovery | Positive | needs_client_input | BR-43-3 p.43; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-008967.step1.purchase.json](test_data/TD-TC-008967.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-008967.step2.timeout-reversal.json](test_data/TD-TC-008967.step2.timeout-reversal.json) |
| TC-008968 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_re | Fault / recovery | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Purchase/Capture | [TD-TC-008968.step1.purchase.json](test_data/TD-TC-008968.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-008968.step2.timeout-reversal.json](test_data/TD-TC-008968.step2.timeout-reversal.json) |
| TC-008969 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no resp | Fault / recovery | Positive | needs_client_input | BR-39-1 p.39; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-008969.step1.purchase.json](test_data/TD-TC-008969.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-008969.step2.timeout-reversal.json](test_data/TD-TC-008969.step2.timeout-reversal.json) |
| TC-008970 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no resp | Idempotency / duplicate / retry | Positive | needs_client_input | BR-47-1 p.47; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-008970.step1.purchase.json](test_data/TD-TC-008970.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-008970.step2.timeout-reversal.json](test_data/TD-TC-008970.step2.timeout-reversal.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-008970.step3.timeout-reversal.json](test_data/TD-TC-008970.step3.timeout-reversal.json) |
|  |  |  |  |  | 4 | Time-out Reversal | [TD-TC-008970.step4.timeout-reversal.json](test_data/TD-TC-008970.step4.timeout-reversal.json) |
| TC-008971 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Pu | Running total / state | Positive | requires_review | p.546; p.546; BR-181-1 p.181 | 1 | Purchase/Capture | [TD-TC-008971.step1.purchase.json](test_data/TD-TC-008971.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-008971.step2.reversal.json](test_data/TD-TC-008971.step2.reversal.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-008971.step3.totals.json](test_data/TD-TC-008971.step3.totals.json) |
| TC-008972 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then To | Running total / state | Positive | requires_review | p.545; BR-181-1 p.181; BR-183-1 p.183 | 1 | Purchase/Capture | [TD-TC-008972.step1.purchase.json](test_data/TD-TC-008972.step1.purchase.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-008972.step2.totals.json](test_data/TD-TC-008972.step2.totals.json) |
| TC-008973 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture on a POS | Interaction (pairwise) | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-FISERV-EMV-GUIDE-50-5 p.50 | 1 | Purchase/Capture | [TD-TC-008973.json](test_data/TD-TC-008973.json) |
| TC-008974 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (Real Ti | Response / oracle check | Positive | needs_client_input | BR-315-6 p.315; BR-317-5 p.317; BR-317-9 p.317 | 1 | Purchase/Capture | [TD-TC-008974.json](test_data/TD-TC-008974.json) |
| TC-008975 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (Transac | Response / oracle check | Positive | needs_client_input | BR-94-5 p.94; BR-607-3 p.607; p.511 | 1 | Purchase/Capture | [TD-TC-008975.json](test_data/TD-TC-008975.json) |
| TC-008976 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (card is | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-008976.json](test_data/TD-TC-008976.json) |
| TC-008977 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending  | Response / oracle check | Positive | needs_client_input | BR-664-4 p.664; BR-545-5 p.545; BR-663-1 p.663 | 1 | Purchase/Capture | [TD-TC-008977.json](test_data/TD-TC-008977.json) |
| TC-008978 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending  | Response / oracle check | Positive | needs_client_input | BR-ATL105-TRANSARMOR-52-3 p.52; BR-240-1 p.240; BR-252-3 p.252 | 1 | Purchase/Capture | [TD-TC-008978.json](test_data/TD-TC-008978.json) |
| TC-008979 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Account Verification with | Happy path | Positive | requires_review | BR-713-1 p.713; p.511; p.83 | 1 | Account Verification | [TD-TC-008979.json](test_data/TD-TC-008979.json) |

### SC-ATL105-D3C1F6EE - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe @ General Retail · unattended CAT
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-1B7DB9D5 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe @ Hospitality · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009526 BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Magnetic Stripe Purchase/Capture → | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009526.json](test_data/TD-TC-009526.json) |
| TC-009527 BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Magnetic Stripe Purchase/Capture ( | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009527.json](test_data/TD-TC-009527.json) |

### SC-ATL105-B45D131F - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe @ Hospitality · unattended CAT
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-E3520A16 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe @ Merchant category 5542 (Automated Fuel Dispensers) · unattended CAT
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009691 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT Magnetic Stripe Purchase/Capture → ap | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009691.json](test_data/TD-TC-009691.json) |
| TC-009692 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT Magnetic Stripe Purchase/Capture (no  | Valid flow | Positive | needs_client_input | p.546; p.39; BR-40-9 p.40 | 1 | Purchase/Capture | [TD-TC-009692.step1.purchase.json](test_data/TD-TC-009692.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009692.step2.timeout-reversal.json](test_data/TD-TC-009692.step2.timeout-reversal.json) |
| TC-009693 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT Magnetic Stripe Purchase/Capture (no  | Invalid state transition | Negative | needs_client_input | p.546; BR-40-13 p.40; BR-39-1 p.39 | 1 | Purchase/Capture | [TD-TC-009693.step1.purchase.json](test_data/TD-TC-009693.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009693.step2.timeout-reversal.json](test_data/TD-TC-009693.step2.timeout-reversal.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009693.step3.timeout-reversal.json](test_data/TD-TC-009693.step3.timeout-reversal.json) |
| TC-009694 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT Magnetic Stripe Purchase/Capture (los | Invalid state transition | Negative | needs_client_input | p.546; BR-40-13 p.40; p.511 | 1 | Purchase/Capture | [TD-TC-009694.step1.purchase.json](test_data/TD-TC-009694.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009694.step2.timeout-reversal.json](test_data/TD-TC-009694.step2.timeout-reversal.json) |

### SC-ATL105-55A48834 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe @ Merchant category 6051 (cryptocurrency purchase) · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009705 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 6051 POS Magnetic Stripe Purchase/Capture → ap | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009705.json](test_data/TD-TC-009705.json) |

### SC-ATL105-4ADF7122 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe @ Merchant category 6211 (high risk security) · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009712 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 6211 POS Magnetic Stripe Purchase/Capture → ap | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009712.json](test_data/TD-TC-009712.json) |

### SC-ATL105-A28F1156 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe @ Petroleum · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009558 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture → a | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009558.json](test_data/TD-TC-009558.json) |
| TC-009559 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, th | Invalid state transition | Negative | needs_client_input | p.546; BR-BUYPASS-PIPS-30-3 p.30; p.511 | 1 | Purchase/Capture | [TD-TC-009559.step1.purchase.json](test_data/TD-TC-009559.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-009559.step2.reversal.json](test_data/TD-TC-009559.step2.reversal.json) |
|  |  |  |  |  | 3 | Purchase Reversal | [TD-TC-009559.step3.reversal.json](test_data/TD-TC-009559.step3.reversal.json) |
| TC-009560 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture (ca | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009560.json](test_data/TD-TC-009560.json) |

### SC-ATL105-8E9C2873 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe @ Petroleum · unattended CAT (fuel machine)
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009606 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture → a | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009606.json](test_data/TD-TC-009606.json) |
| TC-009607 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture (no | Valid flow | Positive | needs_client_input | p.546; p.39; BR-40-9 p.40 | 1 | Purchase/Capture | [TD-TC-009607.step1.purchase.json](test_data/TD-TC-009607.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009607.step2.timeout-reversal.json](test_data/TD-TC-009607.step2.timeout-reversal.json) |
| TC-009608 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture (no | Invalid state transition | Negative | needs_client_input | p.546; BR-40-13 p.40; BR-39-1 p.39 | 1 | Purchase/Capture | [TD-TC-009608.step1.purchase.json](test_data/TD-TC-009608.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009608.step2.timeout-reversal.json](test_data/TD-TC-009608.step2.timeout-reversal.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009608.step3.timeout-reversal.json](test_data/TD-TC-009608.step3.timeout-reversal.json) |
| TC-009609 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture (lo | Invalid state transition | Negative | needs_client_input | p.546; BR-40-13 p.40; p.511 | 1 | Purchase/Capture | [TD-TC-009609.step1.purchase.json](test_data/TD-TC-009609.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009609.step2.timeout-reversal.json](test_data/TD-TC-009609.step2.timeout-reversal.json) |
| TC-009610 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture (ca | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009610.json](test_data/TD-TC-009610.json) |

### SC-ATL105-29733E1E - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe @ Supermarket · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-1927FCFC - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe @ Supermarket · unattended CAT
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-CEFB6DB4 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe @ Utilities · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-F64C26C1 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe @ Utilities · unattended CAT
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-651AE253 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed @ General Retail · attended POS
- Status: valid; context status: general; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009019 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture → approve | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009019.json](test_data/TD-TC-009019.json) |
| TC-009021 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Curr | Happy path | Positive | needs_client_input | p.555; BR-572-3 p.572; p.511 | 1 | Purchase/Capture | [TD-TC-009021.json](test_data/TD-TC-009021.json) |
| TC-009022 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with User | Happy path | Positive | needs_client_input | p.559; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-009022.json](test_data/TD-TC-009022.json) |
| TC-009023 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card | Happy path | Positive | needs_client_input | p.562; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-009023.json](test_data/TD-TC-009023.json) |
| TC-009025 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Frau | Happy path | Positive | needs_client_input | p.583; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-009025.json](test_data/TD-TC-009025.json) |
| TC-009026 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Coun | Happy path | Positive | needs_client_input | p.583; BR-583-3 p.583; p.511 | 1 | Purchase/Capture | [TD-TC-009026.json](test_data/TD-TC-009026.json) |
| TC-009027 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card | Happy path | Positive | needs_client_input | p.511; p.83; p.81 | 1 | Purchase/Capture | [TD-TC-009027.json](test_data/TD-TC-009027.json) |
| TC-009028 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Real | Happy path | Positive | needs_client_input | p.613; BR-614-4 p.614; BR-614-8 p.614 | 1 | Purchase/Capture | [TD-TC-009028.json](test_data/TD-TC-009028.json) |
| TC-009032 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Pur | Single rule broken | Negative | needs_client_input | p.546; p.546; p.84 | 1 | Purchase/Capture | [TD-TC-009032.step1.purchase.json](test_data/TD-TC-009032.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-009032.step2.reversal.json](test_data/TD-TC-009032.step2.reversal.json) |
| TC-009033 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Pur | Single rule broken | Negative | needs_client_input | p.546; p.546; p.511 | 1 | Purchase/Capture | [TD-TC-009033.step1.purchase.json](test_data/TD-TC-009033.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-009033.step2.reversal.json](test_data/TD-TC-009033.step2.reversal.json) |
| TC-009034 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no respo | Single rule broken | Negative | needs_client_input | p.546; p.39; p.40 | 1 | Purchase/Capture | [TD-TC-009034.step1.purchase.json](test_data/TD-TC-009034.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009034.step2.timeout-reversal.json](test_data/TD-TC-009034.step2.timeout-reversal.json) |
| TC-009035 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no respo | Single rule broken | Negative | needs_client_input | p.546; p.39; p.40 | 1 | Purchase/Capture | [TD-TC-009035.step1.purchase.json](test_data/TD-TC-009035.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009035.step2.timeout-reversal.json](test_data/TD-TC-009035.step2.timeout-reversal.json) |
| TC-009036 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with cof  | Decision table | Positive | needs_client_input | BR-53-2 p.53; BR-56-8 p.56; BR-365-5 p.365 | 1 | Purchase/Capture | [TD-TC-009036.json](test_data/TD-TC-009036.json) |
| TC-009038 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with incr | Decision table | Positive | needs_client_input | BR-40-4 p.40; BR-40-13 p.40; BR-44-1 p.44 | 1 | Purchase/Capture | [TD-TC-009038.json](test_data/TD-TC-009038.json) |
| TC-009040 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Pur | Valid flow | Positive | needs_client_input | p.546; p.546; BR-84-9 p.84 | 1 | Purchase/Capture | [TD-TC-009040.step1.purchase.json](test_data/TD-TC-009040.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-009040.step2.reversal.json](test_data/TD-TC-009040.step2.reversal.json) |
| TC-009041 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no respo | Valid flow | Positive | needs_client_input | p.546; p.39; BR-40-9 p.40 | 1 | Purchase/Capture | [TD-TC-009041.step1.purchase.json](test_data/TD-TC-009041.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009041.step2.timeout-reversal.json](test_data/TD-TC-009041.step2.timeout-reversal.json) |
| TC-009042 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Pur | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Purchase/Capture | [TD-TC-009042.step1.purchase.json](test_data/TD-TC-009042.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-009042.step2.void.json](test_data/TD-TC-009042.step2.void.json) |
| TC-009043 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Pur | Valid flow | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Purchase/Capture | [TD-TC-009043.step1.purchase.json](test_data/TD-TC-009043.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase/Capture | [TD-TC-009043.step2.split-tender.json](test_data/TD-TC-009043.step2.split-tender.json) |
| TC-009044 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no respo | Invalid state transition | Negative | needs_client_input | p.546; BR-40-13 p.40; BR-39-1 p.39 | 1 | Purchase/Capture | [TD-TC-009044.step1.purchase.json](test_data/TD-TC-009044.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009044.step2.timeout-reversal.json](test_data/TD-TC-009044.step2.timeout-reversal.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009044.step3.timeout-reversal.json](test_data/TD-TC-009044.step3.timeout-reversal.json) |
| TC-009045 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_bef | Invalid state transition | Negative | needs_client_input | p.546; BR-40-13 p.40; p.511 | 1 | Purchase/Capture | [TD-TC-009045.step1.purchase.json](test_data/TD-TC-009045.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009045.step2.timeout-reversal.json](test_data/TD-TC-009045.step2.timeout-reversal.json) |
| TC-009046 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_res | Fault / recovery | Positive | needs_client_input | BR-43-3 p.43; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-009046.step1.purchase.json](test_data/TD-TC-009046.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009046.step2.timeout-reversal.json](test_data/TD-TC-009046.step2.timeout-reversal.json) |
| TC-009047 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_res | Fault / recovery | Positive | needs_client_input | BR-84-3 p.84; BR-87-3 p.87; BR-368-7 p.368 | 1 | Purchase/Capture | [TD-TC-009047.step1.purchase.json](test_data/TD-TC-009047.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009047.step2.timeout-reversal.json](test_data/TD-TC-009047.step2.timeout-reversal.json) |
| TC-009048 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no respo | Fault / recovery | Positive | needs_client_input | BR-39-1 p.39; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-009048.step1.purchase.json](test_data/TD-TC-009048.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009048.step2.timeout-reversal.json](test_data/TD-TC-009048.step2.timeout-reversal.json) |
| TC-009049 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no respo | Idempotency / duplicate / retry | Positive | needs_client_input | BR-47-1 p.47; p.511; p.83 | 1 | Purchase/Capture | [TD-TC-009049.step1.purchase.json](test_data/TD-TC-009049.step1.purchase.json) |
|  |  |  |  |  | 2 | Time-out Reversal | [TD-TC-009049.step2.timeout-reversal.json](test_data/TD-TC-009049.step2.timeout-reversal.json) |
|  |  |  |  |  | 3 | Time-out Reversal | [TD-TC-009049.step3.timeout-reversal.json](test_data/TD-TC-009049.step3.timeout-reversal.json) |
|  |  |  |  |  | 4 | Time-out Reversal | [TD-TC-009049.step4.timeout-reversal.json](test_data/TD-TC-009049.step4.timeout-reversal.json) |
| TC-009050 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Pur | Running total / state | Positive | requires_review | p.546; p.546; BR-181-1 p.181 | 1 | Purchase/Capture | [TD-TC-009050.step1.purchase.json](test_data/TD-TC-009050.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-009050.step2.reversal.json](test_data/TD-TC-009050.step2.reversal.json) |
|  |  |  |  |  | 3 | TOTALS | [TD-TC-009050.step3.totals.json](test_data/TD-TC-009050.step3.totals.json) |
| TC-009051 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Tot | Running total / state | Positive | requires_review | p.545; BR-181-1 p.181; BR-183-1 p.183 | 1 | Purchase/Capture | [TD-TC-009051.step1.purchase.json](test_data/TD-TC-009051.step1.purchase.json) |
|  |  |  |  |  | 2 | TOTALS | [TD-TC-009051.step2.totals.json](test_data/TD-TC-009051.step2.totals.json) |
| TC-009052 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture on a POS  | Interaction (pairwise) | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-FISERV-EMV-GUIDE-50-5 p.50 | 1 | Purchase/Capture | [TD-TC-009052.json](test_data/TD-TC-009052.json) |
| TC-009053 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (Real Tim | Response / oracle check | Positive | needs_client_input | BR-315-6 p.315; BR-317-5 p.317; BR-317-9 p.317 | 1 | Purchase/Capture | [TD-TC-009053.json](test_data/TD-TC-009053.json) |
| TC-009054 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (Transact | Response / oracle check | Positive | needs_client_input | BR-94-5 p.94; BR-607-3 p.607; p.511 | 1 | Purchase/Capture | [TD-TC-009054.json](test_data/TD-TC-009054.json) |
| TC-009055 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (card iss | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009055.json](test_data/TD-TC-009055.json) |
| TC-009056 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture sending M | Response / oracle check | Positive | needs_client_input | BR-664-4 p.664; BR-545-5 p.545; BR-663-1 p.663 | 1 | Purchase/Capture | [TD-TC-009056.json](test_data/TD-TC-009056.json) |
| TC-009057 BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture sending a | Response / oracle check | Positive | needs_client_input | BR-ATL105-TRANSARMOR-52-3 p.52; BR-240-1 p.240; BR-252-3 p.252 | 1 | Purchase/Capture | [TD-TC-009057.json](test_data/TD-TC-009057.json) |

### SC-ATL105-7B7648CE - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed @ Hospitality · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009530 BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Manual / Keyed Purchase/Capture →  | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009530.json](test_data/TD-TC-009530.json) |
| TC-009531 BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Manual / Keyed Purchase/Capture (c | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009531.json](test_data/TD-TC-009531.json) |

### SC-ATL105-7CC97653 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed @ Merchant category 6051 (cryptocurrency purchase) · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009707 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 6051 POS Manual / Keyed Purchase/Capture → app | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009707.json](test_data/TD-TC-009707.json) |

### SC-ATL105-6A7283D0 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed @ Merchant category 6211 (high risk security) · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009714 BUYPASS ATL105 MasterCard Credit SAMPLE MCC 6211 POS Manual / Keyed Purchase/Capture → app | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009714.json](test_data/TD-TC-009714.json) |

### SC-ATL105-A5A02764 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed @ Petroleum · attended POS
- Status: valid; context status: active; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009564 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Manual / Keyed Purchase/Capture → ap | Happy path | Positive | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009564.json](test_data/TD-TC-009564.json) |
| TC-009565 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, the | Invalid state transition | Negative | needs_client_input | p.546; BR-BUYPASS-PIPS-30-3 p.30; p.511 | 1 | Purchase/Capture | [TD-TC-009565.step1.purchase.json](test_data/TD-TC-009565.step1.purchase.json) |
|  |  |  |  |  | 2 | Purchase Reversal | [TD-TC-009565.step2.reversal.json](test_data/TD-TC-009565.step2.reversal.json) |
|  |  |  |  |  | 3 | Purchase Reversal | [TD-TC-009565.step3.reversal.json](test_data/TD-TC-009565.step3.reversal.json) |
| TC-009566 BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Manual / Keyed Purchase/Capture (car | Response / oracle check | Negative | needs_client_input | p.545; BR-83-2 p.83; BR-84-5 p.84 | 1 | Purchase/Capture | [TD-TC-009566.json](test_data/TD-TC-009566.json) |

### SC-ATL105-1D49A967 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed @ Supermarket · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

### SC-ATL105-D10A1552 - BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed @ Utilities · attended POS
- Status: valid; context status: candidate; supporting rules: BR-104-2, BR-110-2, BR-110-3, BR-110-5, BR-110-6, BR-110-7, BR-110-8, BR-115-3
- **No test cases - awaiting SME** (context pending confirmation)

## BUYPASS ATL105 Data Element Validation (`BR-169EDE9D`)

Supporting citations: p.164; p.235

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation CA Public Key File Load Request – Message structure @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-010507 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS CA Public Key File Load Request – M | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-010507.json](data_element_validation/test_data/TD-TC-010507.json) |
| TC-010508 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS CA Public Key File Load Request – M | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010508.json](data_element_validation/test_data/TD-TC-010508.json) |
| TC-010509 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS CA Public Key File Load Request – M | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010509.json](data_element_validation/test_data/TD-TC-010509.json) |
| TC-010510 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS CA Public Key File Load Request – M | Data element & segment validation | Negative | needs_client_input | p.414 | 1 |  | [TD-TC-010510.json](data_element_validation/test_data/TD-TC-010510.json) |
| TC-010511 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS CA Public Key File Load Request – M | Data element & segment validation | Negative | needs_client_input | p.384 | 1 |  | [TD-TC-010511.json](data_element_validation/test_data/TD-TC-010511.json) |
| TC-010512 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS CA Public Key File Load Request – M | Data element & segment validation | Negative | needs_client_input | p.476 | 1 |  | [TD-TC-010512.json](data_element_validation/test_data/TD-TC-010512.json) |
| TC-010513 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS CA Public Key File Load Request – M | Data element & segment validation | Negative | needs_client_input | p.370 | 1 |  | [TD-TC-010513.json](data_element_validation/test_data/TD-TC-010513.json) |
| TC-010514 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS CA Public Key File Load Request – M | Data element & segment validation | Positive | needs_client_input | p.; p. | 1 |  | [TD-TC-010514.json](data_element_validation/test_data/TD-TC-010514.json) |
| TC-010516 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS CA Public Key File Load Request – M | Data element & segment validation | Negative | ready | BR-190-4 p.190; BR-193-1 p.193; BR-193-4 p.193 | 1 |  | [TD-TC-010516.json](data_element_validation/test_data/TD-TC-010516.json) |
| TC-010517 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS CA Public Key File Load Request – M | Data element & segment validation | Negative | needs_client_input | BR-190-4 p.190; BR-193-1 p.193 | 1 |  | [TD-TC-010517.json](data_element_validation/test_data/TD-TC-010517.json) |
| TC-010518 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS CA Public Key File Load Request – M | Data element & segment validation | Negative | needs_client_input | p. | 1 |  | [TD-TC-010518.json](data_element_validation/test_data/TD-TC-010518.json) |
| TC-010519 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS CA Public Key File Load Request – M | Data element & segment validation | Negative | needs_client_input | BR-190-4 p.190; BR-193-1 p.193 | 1 |  | [TD-TC-010519.json](data_element_validation/test_data/TD-TC-010519.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Communications Test Request – Message fields @ General
- Status: valid; context status: None
- **No test cases** (see coverage/composition_gaps.csv)

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Communications Test Request – Message structure @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-010520 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Communications Test Request – Messa | Data element & segment validation | Positive | requires_review | p.; p. | 1 |  | [TD-TC-010520.json](data_element_validation/test_data/TD-TC-010520.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Date and Time Load Request – Message fields @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-010280 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Date and Time Load Request – Messag | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010280.json](data_element_validation/test_data/TD-TC-010280.json) |
| TC-010281 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Date and Time Load Request – Messag | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010281.json](data_element_validation/test_data/TD-TC-010281.json) |
| TC-010282 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Date and Time Load Request – Messag | Data element & segment validation | Boundary | needs_client_input | p.417 | 1 |  | [TD-TC-010282.json](data_element_validation/test_data/TD-TC-010282.json) |
| TC-010283 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Date and Time Load Request – Messag | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010283.json](data_element_validation/test_data/TD-TC-010283.json) |
| TC-010284 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Date and Time Load Request – Messag | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010284.json](data_element_validation/test_data/TD-TC-010284.json) |
| TC-010285 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Date and Time Load Request – Messag | Data element & segment validation | Negative | needs_client_input | p.388 | 1 |  | [TD-TC-010285.json](data_element_validation/test_data/TD-TC-010285.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Date and Time Load Request – Message structure @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-010531 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Date and Time Load Request – Messag | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010531.json](data_element_validation/test_data/TD-TC-010531.json) |
| TC-010532 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Date and Time Load Request – Messag | Data element & segment validation | Positive | needs_client_input | p.; p. | 1 |  | [TD-TC-010532.json](data_element_validation/test_data/TD-TC-010532.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation EMV Financial Transaction Request – Message structure @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-010398 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010398.json](data_element_validation/test_data/TD-TC-010398.json) |
| TC-010399 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010399.json](data_element_validation/test_data/TD-TC-010399.json) |
| TC-010400 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.400 | 1 |  | [TD-TC-010400.json](data_element_validation/test_data/TD-TC-010400.json) |
| TC-010401 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.363 | 1 |  | [TD-TC-010401.json](data_element_validation/test_data/TD-TC-010401.json) |
| TC-010402 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-010402.json](data_element_validation/test_data/TD-TC-010402.json) |
| TC-010403 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.440 | 1 |  | [TD-TC-010403.json](data_element_validation/test_data/TD-TC-010403.json) |
| TC-010404 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.477 | 1 |  | [TD-TC-010404.json](data_element_validation/test_data/TD-TC-010404.json) |
| TC-010405 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.478 | 1 |  | [TD-TC-010405.json](data_element_validation/test_data/TD-TC-010405.json) |
| TC-010406 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.479 | 1 |  | [TD-TC-010406.json](data_element_validation/test_data/TD-TC-010406.json) |
| TC-010407 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.480 | 1 |  | [TD-TC-010407.json](data_element_validation/test_data/TD-TC-010407.json) |
| TC-010408 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.436 | 1 |  | [TD-TC-010408.json](data_element_validation/test_data/TD-TC-010408.json) |
| TC-010409 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Positive | needs_client_input | p. | 1 |  | [TD-TC-010409.json](data_element_validation/test_data/TD-TC-010409.json) |
| TC-010410 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Positive | needs_client_input | p. | 1 |  | [TD-TC-010410.json](data_element_validation/test_data/TD-TC-010410.json) |
| TC-010411 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Positive | needs_client_input | BR-575-1 p.575; BR-575-4 p.575; BR-575-5 p.575 | 1 |  | [TD-TC-010411.json](data_element_validation/test_data/TD-TC-010411.json) |
| TC-010412 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | ready | BR-62-7 p.62; BR-112-2 p.112; BR-545-1 p.545 | 1 |  | [TD-TC-010412.json](data_element_validation/test_data/TD-TC-010412.json) |
| TC-010413 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | BR-62-7 p.62; BR-112-2 p.112 | 1 |  | [TD-TC-010413.json](data_element_validation/test_data/TD-TC-010413.json) |
| TC-010414 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.[205, 219] | 1 |  | [TD-TC-010414.json](data_element_validation/test_data/TD-TC-010414.json) |
| TC-010415 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | BR-62-7 p.62; BR-112-2 p.112 | 1 |  | [TD-TC-010415.json](data_element_validation/test_data/TD-TC-010415.json) |
| TC-010416 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010416.json](data_element_validation/test_data/TD-TC-010416.json) |
| TC-010417 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010417.json](data_element_validation/test_data/TD-TC-010417.json) |
| TC-010418 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010418.json](data_element_validation/test_data/TD-TC-010418.json) |
| TC-010419 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010419.json](data_element_validation/test_data/TD-TC-010419.json) |
| TC-010420 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010420.json](data_element_validation/test_data/TD-TC-010420.json) |
| TC-010421 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010421.json](data_element_validation/test_data/TD-TC-010421.json) |
| TC-010422 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | blocked_verification | p.400 | 1 |  | [TD-TC-010422.json](data_element_validation/test_data/TD-TC-010422.json) |
| TC-010423 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | blocked_verification | p.400 | 1 |  | [TD-TC-010423.json](data_element_validation/test_data/TD-TC-010423.json) |
| TC-010424 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | blocked_verification | p.400 | 1 |  | [TD-TC-010424.json](data_element_validation/test_data/TD-TC-010424.json) |
| TC-010425 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.363 | 1 |  | [TD-TC-010425.json](data_element_validation/test_data/TD-TC-010425.json) |
| TC-010426 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.363 | 1 |  | [TD-TC-010426.json](data_element_validation/test_data/TD-TC-010426.json) |
| TC-010427 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.363 | 1 |  | [TD-TC-010427.json](data_element_validation/test_data/TD-TC-010427.json) |
| TC-010428 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-010428.json](data_element_validation/test_data/TD-TC-010428.json) |
| TC-010429 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-010429.json](data_element_validation/test_data/TD-TC-010429.json) |
| TC-010430 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-010430.json](data_element_validation/test_data/TD-TC-010430.json) |
| TC-010431 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.440 | 1 |  | [TD-TC-010431.json](data_element_validation/test_data/TD-TC-010431.json) |
| TC-010432 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.440 | 1 |  | [TD-TC-010432.json](data_element_validation/test_data/TD-TC-010432.json) |
| TC-010433 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.440 | 1 |  | [TD-TC-010433.json](data_element_validation/test_data/TD-TC-010433.json) |
| TC-010434 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.477 | 1 |  | [TD-TC-010434.json](data_element_validation/test_data/TD-TC-010434.json) |
| TC-010435 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.477 | 1 |  | [TD-TC-010435.json](data_element_validation/test_data/TD-TC-010435.json) |
| TC-010436 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.477 | 1 |  | [TD-TC-010436.json](data_element_validation/test_data/TD-TC-010436.json) |
| TC-010437 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.478 | 1 |  | [TD-TC-010437.json](data_element_validation/test_data/TD-TC-010437.json) |
| TC-010438 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.478 | 1 |  | [TD-TC-010438.json](data_element_validation/test_data/TD-TC-010438.json) |
| TC-010439 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.478 | 1 |  | [TD-TC-010439.json](data_element_validation/test_data/TD-TC-010439.json) |
| TC-010440 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.479 | 1 |  | [TD-TC-010440.json](data_element_validation/test_data/TD-TC-010440.json) |
| TC-010441 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.479 | 1 |  | [TD-TC-010441.json](data_element_validation/test_data/TD-TC-010441.json) |
| TC-010442 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.479 | 1 |  | [TD-TC-010442.json](data_element_validation/test_data/TD-TC-010442.json) |
| TC-010443 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.480 | 1 |  | [TD-TC-010443.json](data_element_validation/test_data/TD-TC-010443.json) |
| TC-010444 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.480 | 1 |  | [TD-TC-010444.json](data_element_validation/test_data/TD-TC-010444.json) |
| TC-010445 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.480 | 1 |  | [TD-TC-010445.json](data_element_validation/test_data/TD-TC-010445.json) |
| TC-010446 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.436 | 1 |  | [TD-TC-010446.json](data_element_validation/test_data/TD-TC-010446.json) |
| TC-010447 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.436 | 1 |  | [TD-TC-010447.json](data_element_validation/test_data/TD-TC-010447.json) |
| TC-010448 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS EMV Financial Transaction Request – | Data element & segment validation | Negative | needs_client_input | p.436 | 1 |  | [TD-TC-010448.json](data_element_validation/test_data/TD-TC-010448.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Electronic Mail Request – Message structure @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-010455 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Electronic Mail Request – Message s | Data element & segment validation | Positive | needs_client_input | p. | 1 |  | [TD-TC-010455.json](data_element_validation/test_data/TD-TC-010455.json) |
| TC-010456 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Electronic Mail Request – Message s | Data element & segment validation | Positive | needs_client_input | p. | 1 |  | [TD-TC-010456.json](data_element_validation/test_data/TD-TC-010456.json) |
| TC-010457 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Electronic Mail Request – Message s | Data element & segment validation | Negative | ready | BR-ATL105-TRANSARMOR-67-1 p.67 | 1 |  | [TD-TC-010457.json](data_element_validation/test_data/TD-TC-010457.json) |
| TC-010458 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Electronic Mail Request – Message s | Data element & segment validation | Negative | needs_client_input | BR-185-2 p.185; BR-240-3 p.240 | 1 |  | [TD-TC-010458.json](data_element_validation/test_data/TD-TC-010458.json) |
| TC-010459 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Electronic Mail Request – Message s | Data element & segment validation | Negative | needs_client_input | p.[185] | 1 |  | [TD-TC-010459.json](data_element_validation/test_data/TD-TC-010459.json) |
| TC-010460 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Electronic Mail Request – Message s | Data element & segment validation | Negative | needs_client_input | BR-185-2 p.185; BR-240-3 p.240 | 1 |  | [TD-TC-010460.json](data_element_validation/test_data/TD-TC-010460.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Financial Transaction Request – Message structure @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-010354 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010354.json](data_element_validation/test_data/TD-TC-010354.json) |
| TC-010355 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010355.json](data_element_validation/test_data/TD-TC-010355.json) |
| TC-010356 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | needs_client_input | p.400 | 1 |  | [TD-TC-010356.json](data_element_validation/test_data/TD-TC-010356.json) |
| TC-010357 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | needs_client_input | p.363 | 1 |  | [TD-TC-010357.json](data_element_validation/test_data/TD-TC-010357.json) |
| TC-010358 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-010358.json](data_element_validation/test_data/TD-TC-010358.json) |
| TC-010359 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | needs_client_input | p.440 | 1 |  | [TD-TC-010359.json](data_element_validation/test_data/TD-TC-010359.json) |
| TC-010360 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Positive | needs_client_input | p. | 1 |  | [TD-TC-010360.json](data_element_validation/test_data/TD-TC-010360.json) |
| TC-010361 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Positive | needs_client_input | p. | 1 |  | [TD-TC-010361.json](data_element_validation/test_data/TD-TC-010361.json) |
| TC-010362 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Positive | needs_client_input | BR-575-1 p.575; BR-575-4 p.575; BR-575-5 p.575 | 1 |  | [TD-TC-010362.json](data_element_validation/test_data/TD-TC-010362.json) |
| TC-010363 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | ready | BR-62-7 p.62; BR-112-2 p.112; BR-545-1 p.545 | 1 |  | [TD-TC-010363.json](data_element_validation/test_data/TD-TC-010363.json) |
| TC-010364 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | needs_client_input | BR-206-7 p.206 | 1 |  | [TD-TC-010364.json](data_element_validation/test_data/TD-TC-010364.json) |
| TC-010365 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | needs_client_input | BR-62-7 p.62; BR-112-2 p.112 | 1 |  | [TD-TC-010365.json](data_element_validation/test_data/TD-TC-010365.json) |
| TC-010366 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | needs_client_input | p.[167, 219] | 1 |  | [TD-TC-010366.json](data_element_validation/test_data/TD-TC-010366.json) |
| TC-010367 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | needs_client_input | BR-62-7 p.62; BR-112-2 p.112 | 1 |  | [TD-TC-010367.json](data_element_validation/test_data/TD-TC-010367.json) |
| TC-010368 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010368.json](data_element_validation/test_data/TD-TC-010368.json) |
| TC-010369 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010369.json](data_element_validation/test_data/TD-TC-010369.json) |
| TC-010370 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010370.json](data_element_validation/test_data/TD-TC-010370.json) |
| TC-010371 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010371.json](data_element_validation/test_data/TD-TC-010371.json) |
| TC-010372 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010372.json](data_element_validation/test_data/TD-TC-010372.json) |
| TC-010373 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010373.json](data_element_validation/test_data/TD-TC-010373.json) |
| TC-010374 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010374.json](data_element_validation/test_data/TD-TC-010374.json) |
| TC-010375 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010375.json](data_element_validation/test_data/TD-TC-010375.json) |
| TC-010376 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010376.json](data_element_validation/test_data/TD-TC-010376.json) |
| TC-010377 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010377.json](data_element_validation/test_data/TD-TC-010377.json) |
| TC-010378 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | blocked_verification | p.400 | 1 |  | [TD-TC-010378.json](data_element_validation/test_data/TD-TC-010378.json) |
| TC-010379 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | blocked_verification | p.400 | 1 |  | [TD-TC-010379.json](data_element_validation/test_data/TD-TC-010379.json) |
| TC-010380 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | blocked_verification | p.400 | 1 |  | [TD-TC-010380.json](data_element_validation/test_data/TD-TC-010380.json) |
| TC-010381 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | blocked_verification | p.400 | 1 |  | [TD-TC-010381.json](data_element_validation/test_data/TD-TC-010381.json) |
| TC-010382 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | blocked_verification | p.400 | 1 |  | [TD-TC-010382.json](data_element_validation/test_data/TD-TC-010382.json) |
| TC-010383 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | needs_client_input | p.363 | 1 |  | [TD-TC-010383.json](data_element_validation/test_data/TD-TC-010383.json) |
| TC-010384 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | needs_client_input | p.363 | 1 |  | [TD-TC-010384.json](data_element_validation/test_data/TD-TC-010384.json) |
| TC-010385 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | needs_client_input | p.363 | 1 |  | [TD-TC-010385.json](data_element_validation/test_data/TD-TC-010385.json) |
| TC-010386 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | needs_client_input | p.363 | 1 |  | [TD-TC-010386.json](data_element_validation/test_data/TD-TC-010386.json) |
| TC-010387 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | needs_client_input | p.363 | 1 |  | [TD-TC-010387.json](data_element_validation/test_data/TD-TC-010387.json) |
| TC-010388 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-010388.json](data_element_validation/test_data/TD-TC-010388.json) |
| TC-010389 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-010389.json](data_element_validation/test_data/TD-TC-010389.json) |
| TC-010390 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-010390.json](data_element_validation/test_data/TD-TC-010390.json) |
| TC-010391 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-010391.json](data_element_validation/test_data/TD-TC-010391.json) |
| TC-010392 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-010392.json](data_element_validation/test_data/TD-TC-010392.json) |
| TC-010393 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | needs_client_input | p.440 | 1 |  | [TD-TC-010393.json](data_element_validation/test_data/TD-TC-010393.json) |
| TC-010394 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | needs_client_input | p.440 | 1 |  | [TD-TC-010394.json](data_element_validation/test_data/TD-TC-010394.json) |
| TC-010395 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | needs_client_input | p.440 | 1 |  | [TD-TC-010395.json](data_element_validation/test_data/TD-TC-010395.json) |
| TC-010396 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | needs_client_input | p.440 | 1 |  | [TD-TC-010396.json](data_element_validation/test_data/TD-TC-010396.json) |
| TC-010397 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Financial Transaction Request – Mes | Data element & segment validation | Negative | needs_client_input | p.440 | 1 |  | [TD-TC-010397.json](data_element_validation/test_data/TD-TC-010397.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Moneris Key Load Request – Message fields @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-010286 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Moneris Key Load Request – Message  | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010286.json](data_element_validation/test_data/TD-TC-010286.json) |
| TC-010287 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Moneris Key Load Request – Message  | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010287.json](data_element_validation/test_data/TD-TC-010287.json) |
| TC-010288 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Moneris Key Load Request – Message  | Data element & segment validation | Boundary | needs_client_input | p.417 | 1 |  | [TD-TC-010288.json](data_element_validation/test_data/TD-TC-010288.json) |
| TC-010289 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Moneris Key Load Request – Message  | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010289.json](data_element_validation/test_data/TD-TC-010289.json) |
| TC-010290 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Moneris Key Load Request – Message  | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010290.json](data_element_validation/test_data/TD-TC-010290.json) |
| TC-010291 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Moneris Key Load Request – Message  | Data element & segment validation | Negative | needs_client_input | p.388 | 1 |  | [TD-TC-010291.json](data_element_validation/test_data/TD-TC-010291.json) |
| TC-010292 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Moneris Key Load Request – Message  | Data element & segment validation | Negative | needs_client_input | p.487 | 1 |  | [TD-TC-010292.json](data_element_validation/test_data/TD-TC-010292.json) |
| TC-010293 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Moneris Key Load Request – Message  | Data element & segment validation | Negative | needs_client_input | p.487 | 1 |  | [TD-TC-010293.json](data_element_validation/test_data/TD-TC-010293.json) |
| TC-010294 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Moneris Key Load Request – Message  | Data element & segment validation | Boundary | needs_client_input | p.487 | 1 |  | [TD-TC-010294.json](data_element_validation/test_data/TD-TC-010294.json) |
| TC-010295 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Moneris Key Load Request – Message  | Data element & segment validation | Negative | needs_client_input | p.487 | 1 |  | [TD-TC-010295.json](data_element_validation/test_data/TD-TC-010295.json) |
| TC-010296 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Moneris Key Load Request – Message  | Data element & segment validation | Negative | needs_client_input | p.487 | 1 |  | [TD-TC-010296.json](data_element_validation/test_data/TD-TC-010296.json) |
| TC-010297 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Moneris Key Load Request – Message  | Data element & segment validation | Negative | needs_client_input | p.487 | 1 |  | [TD-TC-010297.json](data_element_validation/test_data/TD-TC-010297.json) |
| TC-010298 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Moneris Key Load Request – Message  | Data element & segment validation | Negative | needs_client_input | p.487 | 1 |  | [TD-TC-010298.json](data_element_validation/test_data/TD-TC-010298.json) |
| TC-010299 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Moneris Key Load Request – Message  | Data element & segment validation | Boundary | needs_client_input | p.487 | 1 |  | [TD-TC-010299.json](data_element_validation/test_data/TD-TC-010299.json) |
| TC-010300 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Moneris Key Load Request – Message  | Data element & segment validation | Negative | needs_client_input | p.487 | 1 |  | [TD-TC-010300.json](data_element_validation/test_data/TD-TC-010300.json) |
| TC-010301 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Moneris Key Load Request – Message  | Data element & segment validation | Negative | needs_client_input | p.487 | 1 |  | [TD-TC-010301.json](data_element_validation/test_data/TD-TC-010301.json) |
| TC-010302 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Moneris Key Load Request – Message  | Data element & segment validation | Negative | needs_client_input | p.487 | 1 |  | [TD-TC-010302.json](data_element_validation/test_data/TD-TC-010302.json) |
| TC-010303 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Moneris Key Load Request – Message  | Data element & segment validation | Negative | needs_client_input | p.488 | 1 |  | [TD-TC-010303.json](data_element_validation/test_data/TD-TC-010303.json) |
| TC-010304 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Moneris Key Load Request – Message  | Data element & segment validation | Boundary | needs_client_input | p.488 | 1 |  | [TD-TC-010304.json](data_element_validation/test_data/TD-TC-010304.json) |
| TC-010305 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Moneris Key Load Request – Message  | Data element & segment validation | Negative | needs_client_input | p.488 | 1 |  | [TD-TC-010305.json](data_element_validation/test_data/TD-TC-010305.json) |
| TC-010306 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Moneris Key Load Request – Message  | Data element & segment validation | Negative | needs_client_input | p.488 | 1 |  | [TD-TC-010306.json](data_element_validation/test_data/TD-TC-010306.json) |
| TC-010307 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Moneris Key Load Request – Message  | Data element & segment validation | Negative | needs_client_input | p.488 | 1 |  | [TD-TC-010307.json](data_element_validation/test_data/TD-TC-010307.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Moneris Key Load Request – Message structure @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-010540 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Moneris Key Load Request – Message  | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010540.json](data_element_validation/test_data/TD-TC-010540.json) |
| TC-010541 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Moneris Key Load Request – Message  | Data element & segment validation | Negative | needs_client_input | p.487 | 1 |  | [TD-TC-010541.json](data_element_validation/test_data/TD-TC-010541.json) |
| TC-010542 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Moneris Key Load Request – Message  | Data element & segment validation | Negative | needs_client_input | p.487 | 1 |  | [TD-TC-010542.json](data_element_validation/test_data/TD-TC-010542.json) |
| TC-010543 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Moneris Key Load Request – Message  | Data element & segment validation | Negative | needs_client_input | p.488 | 1 |  | [TD-TC-010543.json](data_element_validation/test_data/TD-TC-010543.json) |
| TC-010544 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Moneris Key Load Request – Message  | Data element & segment validation | Positive | needs_client_input | p.; p. | 1 |  | [TD-TC-010544.json](data_element_validation/test_data/TD-TC-010544.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Phone Load Request – Message fields @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-010308 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Phone Load Request – Message fields | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010308.json](data_element_validation/test_data/TD-TC-010308.json) |
| TC-010309 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Phone Load Request – Message fields | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010309.json](data_element_validation/test_data/TD-TC-010309.json) |
| TC-010310 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Phone Load Request – Message fields | Data element & segment validation | Boundary | needs_client_input | p.417 | 1 |  | [TD-TC-010310.json](data_element_validation/test_data/TD-TC-010310.json) |
| TC-010311 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Phone Load Request – Message fields | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010311.json](data_element_validation/test_data/TD-TC-010311.json) |
| TC-010312 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Phone Load Request – Message fields | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010312.json](data_element_validation/test_data/TD-TC-010312.json) |
| TC-010313 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Phone Load Request – Message fields | Data element & segment validation | Negative | needs_client_input | p.388 | 1 |  | [TD-TC-010313.json](data_element_validation/test_data/TD-TC-010313.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Phone Load Request – Message structure @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-010528 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Phone Load Request – Message struct | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010528.json](data_element_validation/test_data/TD-TC-010528.json) |
| TC-010529 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Phone Load Request – Message struct | Data element & segment validation | Positive | needs_client_input | p.; p. | 1 |  | [TD-TC-010529.json](data_element_validation/test_data/TD-TC-010529.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Proprietary Data Load Request – Message structure @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-010472 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Proprietary Data Load Request – Mes | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-010472.json](data_element_validation/test_data/TD-TC-010472.json) |
| TC-010473 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Proprietary Data Load Request – Mes | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010473.json](data_element_validation/test_data/TD-TC-010473.json) |
| TC-010474 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Proprietary Data Load Request – Mes | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010474.json](data_element_validation/test_data/TD-TC-010474.json) |
| TC-010475 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Proprietary Data Load Request – Mes | Data element & segment validation | Negative | needs_client_input | p.400 | 1 |  | [TD-TC-010475.json](data_element_validation/test_data/TD-TC-010475.json) |
| TC-010476 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Proprietary Data Load Request – Mes | Data element & segment validation | Negative | needs_client_input | p.475 | 1 |  | [TD-TC-010476.json](data_element_validation/test_data/TD-TC-010476.json) |
| TC-010477 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Proprietary Data Load Request – Mes | Data element & segment validation | Negative | needs_client_input | p.472 | 1 |  | [TD-TC-010477.json](data_element_validation/test_data/TD-TC-010477.json) |
| TC-010478 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Proprietary Data Load Request – Mes | Data element & segment validation | Negative | needs_client_input | p.472 | 1 |  | [TD-TC-010478.json](data_element_validation/test_data/TD-TC-010478.json) |
| TC-010479 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Proprietary Data Load Request – Mes | Data element & segment validation | Negative | needs_client_input | p.471 | 1 |  | [TD-TC-010479.json](data_element_validation/test_data/TD-TC-010479.json) |
| TC-010480 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Proprietary Data Load Request – Mes | Data element & segment validation | Negative | needs_client_input | p.473 | 1 |  | [TD-TC-010480.json](data_element_validation/test_data/TD-TC-010480.json) |
| TC-010481 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Proprietary Data Load Request – Mes | Data element & segment validation | Negative | needs_client_input | p.473 | 1 |  | [TD-TC-010481.json](data_element_validation/test_data/TD-TC-010481.json) |
| TC-010482 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Proprietary Data Load Request – Mes | Data element & segment validation | Positive | needs_client_input | p. | 1 |  | [TD-TC-010482.json](data_element_validation/test_data/TD-TC-010482.json) |
| TC-010483 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Proprietary Data Load Request – Mes | Data element & segment validation | Positive | needs_client_input | p. | 1 |  | [TD-TC-010483.json](data_element_validation/test_data/TD-TC-010483.json) |
| TC-010484 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Proprietary Data Load Request – Mes | Data element & segment validation | Negative | ready | BR-469-3 p.469; BR-180-3 p.180; BR-179-5 p.179 | 1 |  | [TD-TC-010484.json](data_element_validation/test_data/TD-TC-010484.json) |
| TC-010485 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Proprietary Data Load Request – Mes | Data element & segment validation | Negative | needs_client_input | BR-469-3 p.469; BR-180-3 p.180 | 1 |  | [TD-TC-010485.json](data_element_validation/test_data/TD-TC-010485.json) |
| TC-010486 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Proprietary Data Load Request – Mes | Data element & segment validation | Negative | needs_client_input | p.[219] | 1 |  | [TD-TC-010486.json](data_element_validation/test_data/TD-TC-010486.json) |
| TC-010487 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Proprietary Data Load Request – Mes | Data element & segment validation | Negative | needs_client_input | BR-469-3 p.469; BR-180-3 p.180 | 1 |  | [TD-TC-010487.json](data_element_validation/test_data/TD-TC-010487.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Segment 100 – Standard Message Data Segment @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009733 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Se | Data element & segment validation | Negative | needs_client_input | p.408 | 1 |  | [TD-TC-009733.json](data_element_validation/test_data/TD-TC-009733.json) |
| TC-009734 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: In | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-009734.json](data_element_validation/test_data/TD-TC-009734.json) |
| TC-009735 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: In | Data element & segment validation | Boundary | needs_client_input | p.386 | 1 |  | [TD-TC-009735.json](data_element_validation/test_data/TD-TC-009735.json) |
| TC-009736 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: In | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-009736.json](data_element_validation/test_data/TD-TC-009736.json) |
| TC-009737 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Re | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-009737.json](data_element_validation/test_data/TD-TC-009737.json) |
| TC-009738 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: In | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-009738.json](data_element_validation/test_data/TD-TC-009738.json) |
| TC-009739 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Te | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-009739.json](data_element_validation/test_data/TD-TC-009739.json) |
| TC-009740 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Te | Data element & segment validation | Boundary | needs_client_input | p.417 | 1 |  | [TD-TC-009740.json](data_element_validation/test_data/TD-TC-009740.json) |
| TC-009741 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Te | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-009741.json](data_element_validation/test_data/TD-TC-009741.json) |
| TC-009742 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Re | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-009742.json](data_element_validation/test_data/TD-TC-009742.json) |
| TC-009743 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Pr | Data element & segment validation | Negative | needs_client_input | p.400 | 1 |  | [TD-TC-009743.json](data_element_validation/test_data/TD-TC-009743.json) |
| TC-009744 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Pr | Data element & segment validation | Negative | needs_client_input | p.400 | 1 |  | [TD-TC-009744.json](data_element_validation/test_data/TD-TC-009744.json) |
| TC-009745 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Re | Data element & segment validation | Negative | needs_client_input | p.400 | 1 |  | [TD-TC-009745.json](data_element_validation/test_data/TD-TC-009745.json) |
| TC-009746 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Ac | Data element & segment validation | Negative | needs_client_input | p.363 | 1 |  | [TD-TC-009746.json](data_element_validation/test_data/TD-TC-009746.json) |
| TC-009747 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Ac | Data element & segment validation | Boundary | needs_client_input | p.363 | 1 |  | [TD-TC-009747.json](data_element_validation/test_data/TD-TC-009747.json) |
| TC-009748 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Re | Data element & segment validation | Negative | needs_client_input | p.363 | 1 |  | [TD-TC-009748.json](data_element_validation/test_data/TD-TC-009748.json) |
| TC-009749 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Ca | Data element & segment validation | Negative | needs_client_input | p.371 | 1 |  | [TD-TC-009749.json](data_element_validation/test_data/TD-TC-009749.json) |
| TC-009750 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Ca | Data element & segment validation | Boundary | needs_client_input | p.371 | 1 |  | [TD-TC-009750.json](data_element_validation/test_data/TD-TC-009750.json) |
| TC-009751 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Ca | Data element & segment validation | Negative | needs_client_input | p.371 | 1 |  | [TD-TC-009751.json](data_element_validation/test_data/TD-TC-009751.json) |
| TC-009752 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: En | Data element & segment validation | Negative | needs_client_input | p.382 | 1 |  | [TD-TC-009752.json](data_element_validation/test_data/TD-TC-009752.json) |
| TC-009753 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: En | Data element & segment validation | Boundary | needs_client_input | p.382 | 1 |  | [TD-TC-009753.json](data_element_validation/test_data/TD-TC-009753.json) |
| TC-009754 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: En | Data element & segment validation | Negative | needs_client_input | p.382 | 1 |  | [TD-TC-009754.json](data_element_validation/test_data/TD-TC-009754.json) |
| TC-009755 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Pu | Data element & segment validation | Negative | needs_client_input | p.401 | 1 |  | [TD-TC-009755.json](data_element_validation/test_data/TD-TC-009755.json) |
| TC-009756 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Pu | Data element & segment validation | Boundary | needs_client_input | p.401 | 1 |  | [TD-TC-009756.json](data_element_validation/test_data/TD-TC-009756.json) |
| TC-009757 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Pu | Data element & segment validation | Negative | needs_client_input | p.401 | 1 |  | [TD-TC-009757.json](data_element_validation/test_data/TD-TC-009757.json) |
| TC-009758 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Pu | Data element & segment validation | Negative | needs_client_input | p.401 | 1 |  | [TD-TC-009758.json](data_element_validation/test_data/TD-TC-009758.json) |
| TC-009759 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Pu | Data element & segment validation | Boundary | needs_client_input | p.401 | 1 |  | [TD-TC-009759.json](data_element_validation/test_data/TD-TC-009759.json) |
| TC-009760 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Pu | Data element & segment validation | Boundary | needs_client_input | p.401 | 1 |  | [TD-TC-009760.json](data_element_validation/test_data/TD-TC-009760.json) |
| TC-009761 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Fu | Data element & segment validation | Negative | needs_client_input | p.385 | 1 |  | [TD-TC-009761.json](data_element_validation/test_data/TD-TC-009761.json) |
| TC-009762 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Fu | Data element & segment validation | Boundary | needs_client_input | p.385 | 1 |  | [TD-TC-009762.json](data_element_validation/test_data/TD-TC-009762.json) |
| TC-009763 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Fu | Data element & segment validation | Negative | needs_client_input | p.385 | 1 |  | [TD-TC-009763.json](data_element_validation/test_data/TD-TC-009763.json) |
| TC-009764 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Fu | Data element & segment validation | Negative | needs_client_input | p.385 | 1 |  | [TD-TC-009764.json](data_element_validation/test_data/TD-TC-009764.json) |
| TC-009765 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Fu | Data element & segment validation | Boundary | needs_client_input | p.385 | 1 |  | [TD-TC-009765.json](data_element_validation/test_data/TD-TC-009765.json) |
| TC-009766 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Fu | Data element & segment validation | Boundary | needs_client_input | p.385 | 1 |  | [TD-TC-009766.json](data_element_validation/test_data/TD-TC-009766.json) |
| TC-009767 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: No | Data element & segment validation | Negative | needs_client_input | p.393; p.393 | 1 |  | [TD-TC-009767.json](data_element_validation/test_data/TD-TC-009767.json) |
| TC-009768 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: No | Data element & segment validation | Boundary | needs_client_input | p.393; p.393 | 1 |  | [TD-TC-009768.json](data_element_validation/test_data/TD-TC-009768.json) |
| TC-009769 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: No | Data element & segment validation | Negative | needs_client_input | p.393; p.393 | 1 |  | [TD-TC-009769.json](data_element_validation/test_data/TD-TC-009769.json) |
| TC-009770 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: No | Data element & segment validation | Negative | needs_client_input | p.393; p.393 | 1 |  | [TD-TC-009770.json](data_element_validation/test_data/TD-TC-009770.json) |
| TC-009771 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: No | Data element & segment validation | Boundary | blocked_verification | p.393; p.393 | 1 |  | [TD-TC-009771.json](data_element_validation/test_data/TD-TC-009771.json) |
| TC-009772 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Ta | Data element & segment validation | Negative | needs_client_input | p.415 | 1 |  | [TD-TC-009772.json](data_element_validation/test_data/TD-TC-009772.json) |
| TC-009773 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Ta | Data element & segment validation | Boundary | needs_client_input | p.415 | 1 |  | [TD-TC-009773.json](data_element_validation/test_data/TD-TC-009773.json) |
| TC-009774 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Ta | Data element & segment validation | Negative | needs_client_input | p.415 | 1 |  | [TD-TC-009774.json](data_element_validation/test_data/TD-TC-009774.json) |
| TC-009775 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Ta | Data element & segment validation | Negative | needs_client_input | p.415 | 1 |  | [TD-TC-009775.json](data_element_validation/test_data/TD-TC-009775.json) |
| TC-009776 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Ta | Data element & segment validation | Negative | needs_client_input | p.415 | 1 |  | [TD-TC-009776.json](data_element_validation/test_data/TD-TC-009776.json) |
| TC-009777 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Ta | Data element & segment validation | Boundary | needs_client_input | p.415 | 1 |  | [TD-TC-009777.json](data_element_validation/test_data/TD-TC-009777.json) |
| TC-009778 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Ta | Data element & segment validation | Boundary | needs_client_input | p.415 | 1 |  | [TD-TC-009778.json](data_element_validation/test_data/TD-TC-009778.json) |
| TC-009779 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Ca | Data element & segment validation | Negative | needs_client_input | p.375 | 1 |  | [TD-TC-009779.json](data_element_validation/test_data/TD-TC-009779.json) |
| TC-009780 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Ca | Data element & segment validation | Boundary | needs_client_input | p.375 | 1 |  | [TD-TC-009780.json](data_element_validation/test_data/TD-TC-009780.json) |
| TC-009781 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Ca | Data element & segment validation | Negative | needs_client_input | p.375 | 1 |  | [TD-TC-009781.json](data_element_validation/test_data/TD-TC-009781.json) |
| TC-009782 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Ca | Data element & segment validation | Negative | needs_client_input | p.375 | 1 |  | [TD-TC-009782.json](data_element_validation/test_data/TD-TC-009782.json) |
| TC-009783 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Ca | Data element & segment validation | Boundary | needs_client_input | p.375 | 1 |  | [TD-TC-009783.json](data_element_validation/test_data/TD-TC-009783.json) |
| TC-009784 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Ca | Data element & segment validation | Boundary | needs_client_input | p.375 | 1 |  | [TD-TC-009784.json](data_element_validation/test_data/TD-TC-009784.json) |
| TC-009785 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Se | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-009785.json](data_element_validation/test_data/TD-TC-009785.json) |
| TC-009786 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Se | Data element & segment validation | Boundary | needs_client_input | p.409 | 1 |  | [TD-TC-009786.json](data_element_validation/test_data/TD-TC-009786.json) |
| TC-009787 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Se | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-009787.json](data_element_validation/test_data/TD-TC-009787.json) |
| TC-009788 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Re | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-009788.json](data_element_validation/test_data/TD-TC-009788.json) |
| TC-009789 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Se | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-009789.json](data_element_validation/test_data/TD-TC-009789.json) |
| TC-009790 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Se | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-009790.json](data_element_validation/test_data/TD-TC-009790.json) |
| TC-009791 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Se | Data element & segment validation | Boundary | needs_client_input | p.409 | 1 |  | [TD-TC-009791.json](data_element_validation/test_data/TD-TC-009791.json) |
| TC-009792 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Se | Data element & segment validation | Boundary | needs_client_input | p.409 | 1 |  | [TD-TC-009792.json](data_element_validation/test_data/TD-TC-009792.json) |
| TC-009793 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Ap | Data element & segment validation | Negative | needs_client_input | p.368 | 1 |  | [TD-TC-009793.json](data_element_validation/test_data/TD-TC-009793.json) |
| TC-009794 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Ap | Data element & segment validation | Boundary | needs_client_input | p.368 | 1 |  | [TD-TC-009794.json](data_element_validation/test_data/TD-TC-009794.json) |
| TC-009795 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Ap | Data element & segment validation | Negative | needs_client_input | p.368 | 1 |  | [TD-TC-009795.json](data_element_validation/test_data/TD-TC-009795.json) |
| TC-009796 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Ap | Data element & segment validation | Negative | needs_client_input | p.368 | 1 |  | [TD-TC-009796.json](data_element_validation/test_data/TD-TC-009796.json) |
| TC-009797 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Lo | Data element & segment validation | Negative | needs_client_input | p.388 | 1 |  | [TD-TC-009797.json](data_element_validation/test_data/TD-TC-009797.json) |
| TC-009798 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Lo | Data element & segment validation | Boundary | needs_client_input | p.388 | 1 |  | [TD-TC-009798.json](data_element_validation/test_data/TD-TC-009798.json) |
| TC-009799 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Lo | Data element & segment validation | Negative | needs_client_input | p.388 | 1 |  | [TD-TC-009799.json](data_element_validation/test_data/TD-TC-009799.json) |
| TC-009800 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Pa | Data element & segment validation | Negative | needs_client_input | p.440 | 1 |  | [TD-TC-009800.json](data_element_validation/test_data/TD-TC-009800.json) |
| TC-009801 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Pa | Data element & segment validation | Boundary | needs_client_input | p.440 | 1 |  | [TD-TC-009801.json](data_element_validation/test_data/TD-TC-009801.json) |
| TC-009802 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Pa | Data element & segment validation | Negative | needs_client_input | p.440 | 1 |  | [TD-TC-009802.json](data_element_validation/test_data/TD-TC-009802.json) |
| TC-009803 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Re | Data element & segment validation | Negative | needs_client_input | p.440 | 1 |  | [TD-TC-009803.json](data_element_validation/test_data/TD-TC-009803.json) |
| TC-009804 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Pa | Data element & segment validation | Negative | needs_client_input | p.440 | 1 |  | [TD-TC-009804.json](data_element_validation/test_data/TD-TC-009804.json) |
| TC-009805 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Se | Data element & segment validation | Negative | needs_client_input | p.406 | 1 |  | [TD-TC-009805.json](data_element_validation/test_data/TD-TC-009805.json) |
| TC-009806 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Se | Data element & segment validation | Negative | needs_client_input | p.406 | 1 |  | [TD-TC-009806.json](data_element_validation/test_data/TD-TC-009806.json) |
| TC-009807 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Ca | Data element & segment validation | Negative | needs_client_input | p.372 | 1 |  | [TD-TC-009807.json](data_element_validation/test_data/TD-TC-009807.json) |
| TC-009808 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Re | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-009808.json](data_element_validation/test_data/TD-TC-009808.json) |
| TC-009809 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Re | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-009809.json](data_element_validation/test_data/TD-TC-009809.json) |
| TC-009810 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Re | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-009810.json](data_element_validation/test_data/TD-TC-009810.json) |
| TC-009811 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Re | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-009811.json](data_element_validation/test_data/TD-TC-009811.json) |
| TC-009812 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Re | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-009812.json](data_element_validation/test_data/TD-TC-009812.json) |
| TC-009813 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Re | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-009813.json](data_element_validation/test_data/TD-TC-009813.json) |
| TC-009814 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Re | Data element & segment validation | Negative | blocked_verification | p.400 | 1 |  | [TD-TC-009814.json](data_element_validation/test_data/TD-TC-009814.json) |
| TC-009815 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Re | Data element & segment validation | Negative | blocked_verification | p.400 | 1 |  | [TD-TC-009815.json](data_element_validation/test_data/TD-TC-009815.json) |
| TC-009816 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Re | Data element & segment validation | Negative | blocked_verification | p.400 | 1 |  | [TD-TC-009816.json](data_element_validation/test_data/TD-TC-009816.json) |
| TC-009817 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Re | Data element & segment validation | Negative | needs_client_input | p.363 | 1 |  | [TD-TC-009817.json](data_element_validation/test_data/TD-TC-009817.json) |
| TC-009818 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Re | Data element & segment validation | Negative | needs_client_input | p.363 | 1 |  | [TD-TC-009818.json](data_element_validation/test_data/TD-TC-009818.json) |
| TC-009819 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Re | Data element & segment validation | Negative | needs_client_input | p.363 | 1 |  | [TD-TC-009819.json](data_element_validation/test_data/TD-TC-009819.json) |
| TC-009820 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Re | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-009820.json](data_element_validation/test_data/TD-TC-009820.json) |
| TC-009821 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Re | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-009821.json](data_element_validation/test_data/TD-TC-009821.json) |
| TC-009822 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Re | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-009822.json](data_element_validation/test_data/TD-TC-009822.json) |
| TC-009823 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Re | Data element & segment validation | Negative | needs_client_input | p.440 | 1 |  | [TD-TC-009823.json](data_element_validation/test_data/TD-TC-009823.json) |
| TC-009824 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Re | Data element & segment validation | Negative | needs_client_input | p.440 | 1 |  | [TD-TC-009824.json](data_element_validation/test_data/TD-TC-009824.json) |
| TC-009825 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Standard Message Data Segment: Re | Data element & segment validation | Negative | needs_client_input | p.440 | 1 |  | [TD-TC-009825.json](data_element_validation/test_data/TD-TC-009825.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Segment 101 – Fleet Data Segment @ General
- Status: valid; context status: None
- **No test cases** (see coverage/composition_gaps.csv)

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Segment 102 – Product Code Data Segment @ General
- Status: valid; context status: None
- **No test cases** (see coverage/composition_gaps.csv)

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Segment 103 – EBT Data Segment @ General
- Status: valid; context status: None
- **No test cases** (see coverage/composition_gaps.csv)

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Segment 104 – Purchase Card Data Segment @ General
- Status: valid; context status: None
- **No test cases** (see coverage/composition_gaps.csv)

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Segment 105 – Totals Data Segment @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009826 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Segment Type | Data element & segment validation | Negative | needs_client_input | p.408 | 1 |  | [TD-TC-009826.json](data_element_validation/test_data/TD-TC-009826.json) |
| TC-009827 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Information  | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-009827.json](data_element_validation/test_data/TD-TC-009827.json) |
| TC-009828 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Information  | Data element & segment validation | Boundary | needs_client_input | p.386 | 1 |  | [TD-TC-009828.json](data_element_validation/test_data/TD-TC-009828.json) |
| TC-009829 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Information  | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-009829.json](data_element_validation/test_data/TD-TC-009829.json) |
| TC-009830 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Required fie | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-009830.json](data_element_validation/test_data/TD-TC-009830.json) |
| TC-009831 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Information  | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-009831.json](data_element_validation/test_data/TD-TC-009831.json) |
| TC-009832 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Terminal Ide | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-009832.json](data_element_validation/test_data/TD-TC-009832.json) |
| TC-009833 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Terminal Ide | Data element & segment validation | Boundary | needs_client_input | p.417 | 1 |  | [TD-TC-009833.json](data_element_validation/test_data/TD-TC-009833.json) |
| TC-009834 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Terminal Ide | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-009834.json](data_element_validation/test_data/TD-TC-009834.json) |
| TC-009835 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Required fie | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-009835.json](data_element_validation/test_data/TD-TC-009835.json) |
| TC-009836 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Prompt Code  | Data element & segment validation | Negative | needs_client_input | p.400 | 1 |  | [TD-TC-009836.json](data_element_validation/test_data/TD-TC-009836.json) |
| TC-009837 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Employee Num | Data element & segment validation | Negative | needs_client_input | p.381 | 1 |  | [TD-TC-009837.json](data_element_validation/test_data/TD-TC-009837.json) |
| TC-009838 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Employee Num | Data element & segment validation | Boundary | needs_client_input | p.381 | 1 |  | [TD-TC-009838.json](data_element_validation/test_data/TD-TC-009838.json) |
| TC-009839 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Employee Num | Data element & segment validation | Negative | needs_client_input | p.381 | 1 |  | [TD-TC-009839.json](data_element_validation/test_data/TD-TC-009839.json) |
| TC-009840 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Employee Num | Data element & segment validation | Negative | needs_client_input | p.381 | 1 |  | [TD-TC-009840.json](data_element_validation/test_data/TD-TC-009840.json) |
| TC-009841 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Password one | Data element & segment validation | Negative | needs_client_input | p.396 | 1 |  | [TD-TC-009841.json](data_element_validation/test_data/TD-TC-009841.json) |
| TC-009842 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Password exa | Data element & segment validation | Boundary | needs_client_input | p.396 | 1 |  | [TD-TC-009842.json](data_element_validation/test_data/TD-TC-009842.json) |
| TC-009843 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Password con | Data element & segment validation | Negative | needs_client_input | p.396 | 1 |  | [TD-TC-009843.json](data_element_validation/test_data/TD-TC-009843.json) |
| TC-009844 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Totals Date  | Data element & segment validation | Negative | needs_client_input | p.419 | 1 |  | [TD-TC-009844.json](data_element_validation/test_data/TD-TC-009844.json) |
| TC-009845 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Totals Date  | Data element & segment validation | Boundary | needs_client_input | p.419 | 1 |  | [TD-TC-009845.json](data_element_validation/test_data/TD-TC-009845.json) |
| TC-009846 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Totals Date  | Data element & segment validation | Negative | needs_client_input | p.419 | 1 |  | [TD-TC-009846.json](data_element_validation/test_data/TD-TC-009846.json) |
| TC-009847 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Required fie | Data element & segment validation | Negative | needs_client_input | p.419 | 1 |  | [TD-TC-009847.json](data_element_validation/test_data/TD-TC-009847.json) |
| TC-009848 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Totals Date  | Data element & segment validation | Negative | needs_client_input | p.419 | 1 |  | [TD-TC-009848.json](data_element_validation/test_data/TD-TC-009848.json) |
| TC-009849 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Totals Date  | Data element & segment validation | Negative | needs_client_input | p.419 | 1 |  | [TD-TC-009849.json](data_element_validation/test_data/TD-TC-009849.json) |
| TC-009850 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Totals Date  | Data element & segment validation | Negative | needs_client_input | p.419 | 1 |  | [TD-TC-009850.json](data_element_validation/test_data/TD-TC-009850.json) |
| TC-009851 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Hardware Ver | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-009851.json](data_element_validation/test_data/TD-TC-009851.json) |
| TC-009852 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Hardware Ver | Data element & segment validation | Boundary | needs_client_input | p.386 | 1 |  | [TD-TC-009852.json](data_element_validation/test_data/TD-TC-009852.json) |
| TC-009853 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Hardware Ver | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-009853.json](data_element_validation/test_data/TD-TC-009853.json) |
| TC-009854 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Required fie | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-009854.json](data_element_validation/test_data/TD-TC-009854.json) |
| TC-009855 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Software Ver | Data element & segment validation | Negative | needs_client_input | p.414 | 1 |  | [TD-TC-009855.json](data_element_validation/test_data/TD-TC-009855.json) |
| TC-009856 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Software Ver | Data element & segment validation | Boundary | needs_client_input | p.414 | 1 |  | [TD-TC-009856.json](data_element_validation/test_data/TD-TC-009856.json) |
| TC-009857 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Software Ver | Data element & segment validation | Negative | needs_client_input | p.414 | 1 |  | [TD-TC-009857.json](data_element_validation/test_data/TD-TC-009857.json) |
| TC-009858 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Required fie | Data element & segment validation | Negative | needs_client_input | p.414 | 1 |  | [TD-TC-009858.json](data_element_validation/test_data/TD-TC-009858.json) |
| TC-009859 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Software Ver | Data element & segment validation | Negative | needs_client_input | p.414 | 1 |  | [TD-TC-009859.json](data_element_validation/test_data/TD-TC-009859.json) |
| TC-009860 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Firmware Ver | Data element & segment validation | Negative | needs_client_input | p.384 | 1 |  | [TD-TC-009860.json](data_element_validation/test_data/TD-TC-009860.json) |
| TC-009861 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Firmware Ver | Data element & segment validation | Boundary | needs_client_input | p.384 | 1 |  | [TD-TC-009861.json](data_element_validation/test_data/TD-TC-009861.json) |
| TC-009862 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Firmware Ver | Data element & segment validation | Negative | needs_client_input | p.384 | 1 |  | [TD-TC-009862.json](data_element_validation/test_data/TD-TC-009862.json) |
| TC-009863 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Required fie | Data element & segment validation | Negative | needs_client_input | p.384 | 1 |  | [TD-TC-009863.json](data_element_validation/test_data/TD-TC-009863.json) |
| TC-009864 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Firmware Ver | Data element & segment validation | Negative | needs_client_input | p.384 | 1 |  | [TD-TC-009864.json](data_element_validation/test_data/TD-TC-009864.json) |
| TC-009865 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Sequence Num | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-009865.json](data_element_validation/test_data/TD-TC-009865.json) |
| TC-009866 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Sequence Num | Data element & segment validation | Boundary | needs_client_input | p.409 | 1 |  | [TD-TC-009866.json](data_element_validation/test_data/TD-TC-009866.json) |
| TC-009867 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Sequence Num | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-009867.json](data_element_validation/test_data/TD-TC-009867.json) |
| TC-009868 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Required fie | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-009868.json](data_element_validation/test_data/TD-TC-009868.json) |
| TC-009869 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Sequence Num | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-009869.json](data_element_validation/test_data/TD-TC-009869.json) |
| TC-009870 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Sequence Num | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-009870.json](data_element_validation/test_data/TD-TC-009870.json) |
| TC-009871 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Sequence Num | Data element & segment validation | Boundary | needs_client_input | p.409 | 1 |  | [TD-TC-009871.json](data_element_validation/test_data/TD-TC-009871.json) |
| TC-009872 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Sequence Num | Data element & segment validation | Boundary | needs_client_input | p.409 | 1 |  | [TD-TC-009872.json](data_element_validation/test_data/TD-TC-009872.json) |
| TC-009873 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Currency Cod | Data element & segment validation | Negative | needs_client_input | p.376 | 1 |  | [TD-TC-009873.json](data_element_validation/test_data/TD-TC-009873.json) |
| TC-009874 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Currency Cod | Data element & segment validation | Boundary | needs_client_input | p.376 | 1 |  | [TD-TC-009874.json](data_element_validation/test_data/TD-TC-009874.json) |
| TC-009875 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Currency Cod | Data element & segment validation | Negative | needs_client_input | p.376 | 1 |  | [TD-TC-009875.json](data_element_validation/test_data/TD-TC-009875.json) |
| TC-009876 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Currency Cod | Data element & segment validation | Negative | needs_client_input | p.376 | 1 |  | [TD-TC-009876.json](data_element_validation/test_data/TD-TC-009876.json) |
| TC-009877 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Grand Total  | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-009877.json](data_element_validation/test_data/TD-TC-009877.json) |
| TC-009878 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Grand Total  | Data element & segment validation | Boundary | needs_client_input | p.386 | 1 |  | [TD-TC-009878.json](data_element_validation/test_data/TD-TC-009878.json) |
| TC-009879 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Grand Total  | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-009879.json](data_element_validation/test_data/TD-TC-009879.json) |
| TC-009880 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Required fie | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-009880.json](data_element_validation/test_data/TD-TC-009880.json) |
| TC-009881 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Grand Total  | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-009881.json](data_element_validation/test_data/TD-TC-009881.json) |
| TC-009882 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Grand Total  | Data element & segment validation | Boundary | needs_client_input | p.386 | 1 |  | [TD-TC-009882.json](data_element_validation/test_data/TD-TC-009882.json) |
| TC-009883 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Grand Total  | Data element & segment validation | Boundary | needs_client_input | p.386 | 1 |  | [TD-TC-009883.json](data_element_validation/test_data/TD-TC-009883.json) |
| TC-009884 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Card Label o | Data element & segment validation | Negative | needs_client_input | p.372 | 1 |  | [TD-TC-009884.json](data_element_validation/test_data/TD-TC-009884.json) |
| TC-009885 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Card Label e | Data element & segment validation | Boundary | needs_client_input | p.372 | 1 |  | [TD-TC-009885.json](data_element_validation/test_data/TD-TC-009885.json) |
| TC-009886 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Card Label c | Data element & segment validation | Negative | needs_client_input | p.372 | 1 |  | [TD-TC-009886.json](data_element_validation/test_data/TD-TC-009886.json) |
| TC-009887 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Required fie | Data element & segment validation | Negative | needs_client_input | p.372 | 1 |  | [TD-TC-009887.json](data_element_validation/test_data/TD-TC-009887.json) |
| TC-009888 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Card Label v | Data element & segment validation | Negative | needs_client_input | p.372 | 1 |  | [TD-TC-009888.json](data_element_validation/test_data/TD-TC-009888.json) |
| TC-009889 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Card Label o | Data element & segment validation | Negative | needs_client_input | p.372 | 1 |  | [TD-TC-009889.json](data_element_validation/test_data/TD-TC-009889.json) |
| TC-009890 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Card Type To | Data element & segment validation | Negative | needs_client_input | p.375 | 1 |  | [TD-TC-009890.json](data_element_validation/test_data/TD-TC-009890.json) |
| TC-009891 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Card Type To | Data element & segment validation | Boundary | needs_client_input | p.375 | 1 |  | [TD-TC-009891.json](data_element_validation/test_data/TD-TC-009891.json) |
| TC-009892 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Card Type To | Data element & segment validation | Negative | needs_client_input | p.375 | 1 |  | [TD-TC-009892.json](data_element_validation/test_data/TD-TC-009892.json) |
| TC-009893 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Required fie | Data element & segment validation | Negative | needs_client_input | p.375 | 1 |  | [TD-TC-009893.json](data_element_validation/test_data/TD-TC-009893.json) |
| TC-009894 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Card Type To | Data element & segment validation | Negative | needs_client_input | p.375 | 1 |  | [TD-TC-009894.json](data_element_validation/test_data/TD-TC-009894.json) |
| TC-009895 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Card Type To | Data element & segment validation | Negative | needs_client_input | p.375 | 1 |  | [TD-TC-009895.json](data_element_validation/test_data/TD-TC-009895.json) |
| TC-009896 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Card Type To | Data element & segment validation | Boundary | needs_client_input | p.375 | 1 |  | [TD-TC-009896.json](data_element_validation/test_data/TD-TC-009896.json) |
| TC-009897 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Card Type To | Data element & segment validation | Boundary | needs_client_input | p.375 | 1 |  | [TD-TC-009897.json](data_element_validation/test_data/TD-TC-009897.json) |
| TC-009898 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Card Type To | Data element & segment validation | Negative | needs_client_input | p.374 | 1 |  | [TD-TC-009898.json](data_element_validation/test_data/TD-TC-009898.json) |
| TC-009899 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Card Type To | Data element & segment validation | Boundary | needs_client_input | p.374 | 1 |  | [TD-TC-009899.json](data_element_validation/test_data/TD-TC-009899.json) |
| TC-009900 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Card Type To | Data element & segment validation | Negative | needs_client_input | p.374 | 1 |  | [TD-TC-009900.json](data_element_validation/test_data/TD-TC-009900.json) |
| TC-009901 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Required fie | Data element & segment validation | Negative | needs_client_input | p.374 | 1 |  | [TD-TC-009901.json](data_element_validation/test_data/TD-TC-009901.json) |
| TC-009902 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Card Type To | Data element & segment validation | Negative | needs_client_input | p.374 | 1 |  | [TD-TC-009902.json](data_element_validation/test_data/TD-TC-009902.json) |
| TC-009903 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Card Type To | Data element & segment validation | Boundary | needs_client_input | p.374 | 1 |  | [TD-TC-009903.json](data_element_validation/test_data/TD-TC-009903.json) |
| TC-009904 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Card Type To | Data element & segment validation | Boundary | needs_client_input | p.374 | 1 |  | [TD-TC-009904.json](data_element_validation/test_data/TD-TC-009904.json) |
| TC-009905 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Segment Leng | Data element & segment validation | Negative | needs_client_input | p.406 | 1 |  | [TD-TC-009905.json](data_element_validation/test_data/TD-TC-009905.json) |
| TC-009906 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals Data Segment: Segment Leng | Data element & segment validation | Negative | needs_client_input | p.406 | 1 |  | [TD-TC-009906.json](data_element_validation/test_data/TD-TC-009906.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Segment 108 – Loyalty Card Data Segment @ General
- Status: valid; context status: None
- **No test cases** (see coverage/composition_gaps.csv)

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Segment 109 – Electronic Mail Data Segment @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009907 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Seg | Data element & segment validation | Negative | needs_client_input | p.408 | 1 |  | [TD-TC-009907.json](data_element_validation/test_data/TD-TC-009907.json) |
| TC-009908 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Inf | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-009908.json](data_element_validation/test_data/TD-TC-009908.json) |
| TC-009909 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Inf | Data element & segment validation | Boundary | needs_client_input | p.386 | 1 |  | [TD-TC-009909.json](data_element_validation/test_data/TD-TC-009909.json) |
| TC-009910 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Inf | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-009910.json](data_element_validation/test_data/TD-TC-009910.json) |
| TC-009911 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Req | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-009911.json](data_element_validation/test_data/TD-TC-009911.json) |
| TC-009912 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Inf | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-009912.json](data_element_validation/test_data/TD-TC-009912.json) |
| TC-009913 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Ter | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-009913.json](data_element_validation/test_data/TD-TC-009913.json) |
| TC-009914 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Ter | Data element & segment validation | Boundary | needs_client_input | p.417 | 1 |  | [TD-TC-009914.json](data_element_validation/test_data/TD-TC-009914.json) |
| TC-009915 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Ter | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-009915.json](data_element_validation/test_data/TD-TC-009915.json) |
| TC-009916 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Req | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-009916.json](data_element_validation/test_data/TD-TC-009916.json) |
| TC-009917 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Pro | Data element & segment validation | Negative | needs_client_input | p.400 | 1 |  | [TD-TC-009917.json](data_element_validation/test_data/TD-TC-009917.json) |
| TC-009918 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Pro | Data element & segment validation | Negative | needs_client_input | p.400 | 1 |  | [TD-TC-009918.json](data_element_validation/test_data/TD-TC-009918.json) |
| TC-009919 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Req | Data element & segment validation | Negative | needs_client_input | p.400 | 1 |  | [TD-TC-009919.json](data_element_validation/test_data/TD-TC-009919.json) |
| TC-009920 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Blo | Data element & segment validation | Negative | needs_client_input | p.370 | 1 |  | [TD-TC-009920.json](data_element_validation/test_data/TD-TC-009920.json) |
| TC-009921 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Blo | Data element & segment validation | Boundary | needs_client_input | p.370 | 1 |  | [TD-TC-009921.json](data_element_validation/test_data/TD-TC-009921.json) |
| TC-009922 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Blo | Data element & segment validation | Negative | needs_client_input | p.370 | 1 |  | [TD-TC-009922.json](data_element_validation/test_data/TD-TC-009922.json) |
| TC-009923 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Req | Data element & segment validation | Negative | needs_client_input | p.370 | 1 |  | [TD-TC-009923.json](data_element_validation/test_data/TD-TC-009923.json) |
| TC-009924 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Blo | Data element & segment validation | Negative | needs_client_input | p.370 | 1 |  | [TD-TC-009924.json](data_element_validation/test_data/TD-TC-009924.json) |
| TC-009925 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Blo | Data element & segment validation | Negative | needs_client_input | p.370 | 1 |  | [TD-TC-009925.json](data_element_validation/test_data/TD-TC-009925.json) |
| TC-009926 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Emp | Data element & segment validation | Negative | needs_client_input | p.381 | 1 |  | [TD-TC-009926.json](data_element_validation/test_data/TD-TC-009926.json) |
| TC-009927 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Emp | Data element & segment validation | Boundary | needs_client_input | p.381 | 1 |  | [TD-TC-009927.json](data_element_validation/test_data/TD-TC-009927.json) |
| TC-009928 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Emp | Data element & segment validation | Negative | needs_client_input | p.381 | 1 |  | [TD-TC-009928.json](data_element_validation/test_data/TD-TC-009928.json) |
| TC-009929 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Emp | Data element & segment validation | Negative | needs_client_input | p.381 | 1 |  | [TD-TC-009929.json](data_element_validation/test_data/TD-TC-009929.json) |
| TC-009930 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Pas | Data element & segment validation | Negative | needs_client_input | p.396 | 1 |  | [TD-TC-009930.json](data_element_validation/test_data/TD-TC-009930.json) |
| TC-009931 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Pas | Data element & segment validation | Boundary | needs_client_input | p.396 | 1 |  | [TD-TC-009931.json](data_element_validation/test_data/TD-TC-009931.json) |
| TC-009932 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Pas | Data element & segment validation | Negative | needs_client_input | p.396 | 1 |  | [TD-TC-009932.json](data_element_validation/test_data/TD-TC-009932.json) |
| TC-009933 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Seq | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-009933.json](data_element_validation/test_data/TD-TC-009933.json) |
| TC-009934 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Seq | Data element & segment validation | Boundary | needs_client_input | p.409 | 1 |  | [TD-TC-009934.json](data_element_validation/test_data/TD-TC-009934.json) |
| TC-009935 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Seq | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-009935.json](data_element_validation/test_data/TD-TC-009935.json) |
| TC-009936 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Req | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-009936.json](data_element_validation/test_data/TD-TC-009936.json) |
| TC-009937 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Seq | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-009937.json](data_element_validation/test_data/TD-TC-009937.json) |
| TC-009938 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Seq | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-009938.json](data_element_validation/test_data/TD-TC-009938.json) |
| TC-009939 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Seq | Data element & segment validation | Boundary | needs_client_input | p.409 | 1 |  | [TD-TC-009939.json](data_element_validation/test_data/TD-TC-009939.json) |
| TC-009940 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Seq | Data element & segment validation | Boundary | needs_client_input | p.409 | 1 |  | [TD-TC-009940.json](data_element_validation/test_data/TD-TC-009940.json) |
| TC-009941 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Loc | Data element & segment validation | Negative | needs_client_input | p.389 | 1 |  | [TD-TC-009941.json](data_element_validation/test_data/TD-TC-009941.json) |
| TC-009942 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Loc | Data element & segment validation | Boundary | needs_client_input | p.389 | 1 |  | [TD-TC-009942.json](data_element_validation/test_data/TD-TC-009942.json) |
| TC-009943 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Loc | Data element & segment validation | Negative | needs_client_input | p.389 | 1 |  | [TD-TC-009943.json](data_element_validation/test_data/TD-TC-009943.json) |
| TC-009944 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Loc | Data element & segment validation | Negative | needs_client_input | p.389 | 1 |  | [TD-TC-009944.json](data_element_validation/test_data/TD-TC-009944.json) |
| TC-009945 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Loc | Data element & segment validation | Negative | needs_client_input | p.389 | 1 |  | [TD-TC-009945.json](data_element_validation/test_data/TD-TC-009945.json) |
| TC-009946 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Ext | Data element & segment validation | Negative | needs_client_input | p.383 | 1 |  | [TD-TC-009946.json](data_element_validation/test_data/TD-TC-009946.json) |
| TC-009947 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Ext | Data element & segment validation | Boundary | needs_client_input | p.383 | 1 |  | [TD-TC-009947.json](data_element_validation/test_data/TD-TC-009947.json) |
| TC-009948 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Ext | Data element & segment validation | Negative | needs_client_input | p.383 | 1 |  | [TD-TC-009948.json](data_element_validation/test_data/TD-TC-009948.json) |
| TC-009949 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Ext | Data element & segment validation | Negative | needs_client_input | p.383 | 1 |  | [TD-TC-009949.json](data_element_validation/test_data/TD-TC-009949.json) |
| TC-009950 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Ext | Data element & segment validation | Negative | needs_client_input | p.383 | 1 |  | [TD-TC-009950.json](data_element_validation/test_data/TD-TC-009950.json) |
| TC-009951 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Ext | Data element & segment validation | Negative | needs_client_input | p.384 | 1 |  | [TD-TC-009951.json](data_element_validation/test_data/TD-TC-009951.json) |
| TC-009952 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Ext | Data element & segment validation | Boundary | needs_client_input | p.384 | 1 |  | [TD-TC-009952.json](data_element_validation/test_data/TD-TC-009952.json) |
| TC-009953 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Ext | Data element & segment validation | Negative | needs_client_input | p.384 | 1 |  | [TD-TC-009953.json](data_element_validation/test_data/TD-TC-009953.json) |
| TC-009954 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Ext | Data element & segment validation | Negative | needs_client_input | p.384 | 1 |  | [TD-TC-009954.json](data_element_validation/test_data/TD-TC-009954.json) |
| TC-009955 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Ext | Data element & segment validation | Negative | needs_client_input | p.384 | 1 |  | [TD-TC-009955.json](data_element_validation/test_data/TD-TC-009955.json) |
| TC-009956 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Tex | Data element & segment validation | Negative | needs_client_input | p.418 | 1 |  | [TD-TC-009956.json](data_element_validation/test_data/TD-TC-009956.json) |
| TC-009957 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Tex | Data element & segment validation | Boundary | needs_client_input | p.418 | 1 |  | [TD-TC-009957.json](data_element_validation/test_data/TD-TC-009957.json) |
| TC-009958 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Tex | Data element & segment validation | Negative | needs_client_input | p.418 | 1 |  | [TD-TC-009958.json](data_element_validation/test_data/TD-TC-009958.json) |
| TC-009959 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Tex | Data element & segment validation | Negative | needs_client_input | p.418 | 1 |  | [TD-TC-009959.json](data_element_validation/test_data/TD-TC-009959.json) |
| TC-009960 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Tex | Data element & segment validation | Negative | needs_client_input | p.418 | 1 |  | [TD-TC-009960.json](data_element_validation/test_data/TD-TC-009960.json) |
| TC-009961 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Tex | Data element & segment validation | Boundary | needs_client_input | p.418 | 1 |  | [TD-TC-009961.json](data_element_validation/test_data/TD-TC-009961.json) |
| TC-009962 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Tex | Data element & segment validation | Boundary | needs_client_input | p.418 | 1 |  | [TD-TC-009962.json](data_element_validation/test_data/TD-TC-009962.json) |
| TC-009963 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Tex | Data element & segment validation | Negative | needs_client_input | p.418 | 1 |  | [TD-TC-009963.json](data_element_validation/test_data/TD-TC-009963.json) |
| TC-009964 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Tex | Data element & segment validation | Boundary | needs_client_input | p.418 | 1 |  | [TD-TC-009964.json](data_element_validation/test_data/TD-TC-009964.json) |
| TC-009965 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Tex | Data element & segment validation | Negative | needs_client_input | p.418 | 1 |  | [TD-TC-009965.json](data_element_validation/test_data/TD-TC-009965.json) |
| TC-009966 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Seg | Data element & segment validation | Negative | needs_client_input | p.406 | 1 |  | [TD-TC-009966.json](data_element_validation/test_data/TD-TC-009966.json) |
| TC-009967 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Electronic Mail Data Segment: Seg | Data element & segment validation | Negative | needs_client_input | p.406 | 1 |  | [TD-TC-009967.json](data_element_validation/test_data/TD-TC-009967.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Segment 110 – Check Data Segment @ General
- Status: valid; context status: None
- **No test cases** (see coverage/composition_gaps.csv)

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Segment 111 – Variable Information Data Segment @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009968 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment | Data element & segment validation | Negative | needs_client_input | p.408 | 1 |  | [TD-TC-009968.json](data_element_validation/test_data/TD-TC-009968.json) |
| TC-009969 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment | Data element & segment validation | Negative | needs_client_input | p.422 | 1 |  | [TD-TC-009969.json](data_element_validation/test_data/TD-TC-009969.json) |
| TC-009970 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment | Data element & segment validation | Negative | needs_client_input | p.422 | 1 |  | [TD-TC-009970.json](data_element_validation/test_data/TD-TC-009970.json) |
| TC-009971 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment | Data element & segment validation | Negative | needs_client_input | p.422 | 1 |  | [TD-TC-009971.json](data_element_validation/test_data/TD-TC-009971.json) |
| TC-009972 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment | Data element & segment validation | Negative | needs_client_input | p.422 | 1 |  | [TD-TC-009972.json](data_element_validation/test_data/TD-TC-009972.json) |
| TC-009973 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment | Data element & segment validation | Negative | needs_client_input | p.422 | 1 |  | [TD-TC-009973.json](data_element_validation/test_data/TD-TC-009973.json) |
| TC-009974 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment | Data element & segment validation | Negative | needs_client_input | p.425 | 1 |  | [TD-TC-009974.json](data_element_validation/test_data/TD-TC-009974.json) |
| TC-009975 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment | Data element & segment validation | Negative | needs_client_input | p.425 | 1 |  | [TD-TC-009975.json](data_element_validation/test_data/TD-TC-009975.json) |
| TC-009976 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment | Data element & segment validation | Negative | needs_client_input | p.425 | 1 |  | [TD-TC-009976.json](data_element_validation/test_data/TD-TC-009976.json) |
| TC-009977 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment | Data element & segment validation | Negative | needs_client_input | p.425 | 1 |  | [TD-TC-009977.json](data_element_validation/test_data/TD-TC-009977.json) |
| TC-009978 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment | Data element & segment validation | Negative | needs_client_input | p.425 | 1 |  | [TD-TC-009978.json](data_element_validation/test_data/TD-TC-009978.json) |
| TC-009979 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment | Data element & segment validation | Boundary | needs_client_input | p.425 | 1 |  | [TD-TC-009979.json](data_element_validation/test_data/TD-TC-009979.json) |
| TC-009980 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment | Data element & segment validation | Boundary | needs_client_input | p.425 | 1 |  | [TD-TC-009980.json](data_element_validation/test_data/TD-TC-009980.json) |
| TC-009981 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment | Data element & segment validation | Negative | needs_client_input | p.426 | 1 |  | [TD-TC-009981.json](data_element_validation/test_data/TD-TC-009981.json) |
| TC-009982 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment | Data element & segment validation | Negative | needs_client_input | p.426 | 1 |  | [TD-TC-009982.json](data_element_validation/test_data/TD-TC-009982.json) |
| TC-009983 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment | Data element & segment validation | Negative | needs_client_input | p.426 | 1 |  | [TD-TC-009983.json](data_element_validation/test_data/TD-TC-009983.json) |
| TC-009984 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment | Data element & segment validation | Negative | needs_client_input | p.406 | 1 |  | [TD-TC-009984.json](data_element_validation/test_data/TD-TC-009984.json) |
| TC-009985 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment | Data element & segment validation | Negative | needs_client_input | p.406 | 1 |  | [TD-TC-009985.json](data_element_validation/test_data/TD-TC-009985.json) |
| TC-009986 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment | Data element & segment validation | Negative | blocked_no_test_data | p.425 | 1 |  | - |
| TC-009987 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment | Data element & segment validation | Negative | requires_review | p.575; p.575 | 1 |  | [TD-TC-009987.json](data_element_validation/test_data/TD-TC-009987.json) |
| TC-009988 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment | Data element & segment validation | Negative | requires_review | p.589; p.589 | 1 |  | [TD-TC-009988.json](data_element_validation/test_data/TD-TC-009988.json) |
| TC-009989 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment | Data element & segment validation | Negative | blocked_verification | p.422 | 1 |  | [TD-TC-009989.json](data_element_validation/test_data/TD-TC-009989.json) |
| TC-009990 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment | Data element & segment validation | Negative | blocked_verification | p.422 | 1 |  | [TD-TC-009990.json](data_element_validation/test_data/TD-TC-009990.json) |
| TC-009991 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment | Data element & segment validation | Negative | blocked_verification | p.422 | 1 |  | [TD-TC-009991.json](data_element_validation/test_data/TD-TC-009991.json) |
| TC-009992 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment | Data element & segment validation | Negative | blocked_verification | p.425 | 1 |  | [TD-TC-009992.json](data_element_validation/test_data/TD-TC-009992.json) |
| TC-009993 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment | Data element & segment validation | Negative | blocked_verification | p.425 | 1 |  | [TD-TC-009993.json](data_element_validation/test_data/TD-TC-009993.json) |
| TC-009994 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment | Data element & segment validation | Negative | blocked_verification | p.425 | 1 |  | [TD-TC-009994.json](data_element_validation/test_data/TD-TC-009994.json) |
| TC-009995 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment | Data element & segment validation | Negative | blocked_verification | p.426 | 1 |  | [TD-TC-009995.json](data_element_validation/test_data/TD-TC-009995.json) |
| TC-009996 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment | Data element & segment validation | Negative | blocked_verification | p.426 | 1 |  | [TD-TC-009996.json](data_element_validation/test_data/TD-TC-009996.json) |
| TC-009997 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Variable Information Data Segment | Data element & segment validation | Negative | blocked_verification | p.426 | 1 |  | [TD-TC-009997.json](data_element_validation/test_data/TD-TC-009997.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Segment 113 – ECA/ TeleCheck Data Segment Format ® @ General
- Status: valid; context status: None
- **No test cases** (see coverage/composition_gaps.csv)

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Segment 114 – SKU Data Segment @ General
- Status: valid; context status: None
- **No test cases** (see coverage/composition_gaps.csv)

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Segment 116 – TransArmor Load Data Segment @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-009998 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Seg | Data element & segment validation | Negative | needs_client_input | p.408 | 1 |  | [TD-TC-009998.json](data_element_validation/test_data/TD-TC-009998.json) |
| TC-009999 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Seq | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-009999.json](data_element_validation/test_data/TD-TC-009999.json) |
| TC-010000 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Seq | Data element & segment validation | Boundary | needs_client_input | p.409 | 1 |  | [TD-TC-010000.json](data_element_validation/test_data/TD-TC-010000.json) |
| TC-010001 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Seq | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-010001.json](data_element_validation/test_data/TD-TC-010001.json) |
| TC-010002 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Req | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-010002.json](data_element_validation/test_data/TD-TC-010002.json) |
| TC-010003 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Seq | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-010003.json](data_element_validation/test_data/TD-TC-010003.json) |
| TC-010004 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Seq | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-010004.json](data_element_validation/test_data/TD-TC-010004.json) |
| TC-010005 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Seq | Data element & segment validation | Boundary | needs_client_input | p.409 | 1 |  | [TD-TC-010005.json](data_element_validation/test_data/TD-TC-010005.json) |
| TC-010006 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Seq | Data element & segment validation | Boundary | needs_client_input | p.409 | 1 |  | [TD-TC-010006.json](data_element_validation/test_data/TD-TC-010006.json) |
| TC-010007 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Ter | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010007.json](data_element_validation/test_data/TD-TC-010007.json) |
| TC-010008 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Ter | Data element & segment validation | Boundary | needs_client_input | p.417 | 1 |  | [TD-TC-010008.json](data_element_validation/test_data/TD-TC-010008.json) |
| TC-010009 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Ter | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010009.json](data_element_validation/test_data/TD-TC-010009.json) |
| TC-010010 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Req | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010010.json](data_element_validation/test_data/TD-TC-010010.json) |
| TC-010011 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Loa | Data element & segment validation | Negative | needs_client_input | p.388 | 1 |  | [TD-TC-010011.json](data_element_validation/test_data/TD-TC-010011.json) |
| TC-010012 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Har | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010012.json](data_element_validation/test_data/TD-TC-010012.json) |
| TC-010013 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Har | Data element & segment validation | Boundary | needs_client_input | p.386 | 1 |  | [TD-TC-010013.json](data_element_validation/test_data/TD-TC-010013.json) |
| TC-010014 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Har | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010014.json](data_element_validation/test_data/TD-TC-010014.json) |
| TC-010015 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Req | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010015.json](data_element_validation/test_data/TD-TC-010015.json) |
| TC-010016 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Sof | Data element & segment validation | Negative | needs_client_input | p.414 | 1 |  | [TD-TC-010016.json](data_element_validation/test_data/TD-TC-010016.json) |
| TC-010017 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Sof | Data element & segment validation | Boundary | needs_client_input | p.414 | 1 |  | [TD-TC-010017.json](data_element_validation/test_data/TD-TC-010017.json) |
| TC-010018 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Sof | Data element & segment validation | Negative | needs_client_input | p.414 | 1 |  | [TD-TC-010018.json](data_element_validation/test_data/TD-TC-010018.json) |
| TC-010019 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Req | Data element & segment validation | Negative | needs_client_input | p.414 | 1 |  | [TD-TC-010019.json](data_element_validation/test_data/TD-TC-010019.json) |
| TC-010020 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Sof | Data element & segment validation | Negative | needs_client_input | p.414 | 1 |  | [TD-TC-010020.json](data_element_validation/test_data/TD-TC-010020.json) |
| TC-010021 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Fir | Data element & segment validation | Negative | needs_client_input | p.384 | 1 |  | [TD-TC-010021.json](data_element_validation/test_data/TD-TC-010021.json) |
| TC-010022 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Fir | Data element & segment validation | Boundary | needs_client_input | p.384 | 1 |  | [TD-TC-010022.json](data_element_validation/test_data/TD-TC-010022.json) |
| TC-010023 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Fir | Data element & segment validation | Negative | needs_client_input | p.384 | 1 |  | [TD-TC-010023.json](data_element_validation/test_data/TD-TC-010023.json) |
| TC-010024 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Req | Data element & segment validation | Negative | needs_client_input | p.384 | 1 |  | [TD-TC-010024.json](data_element_validation/test_data/TD-TC-010024.json) |
| TC-010025 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Fir | Data element & segment validation | Negative | needs_client_input | p.384 | 1 |  | [TD-TC-010025.json](data_element_validation/test_data/TD-TC-010025.json) |
| TC-010026 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Key | Data element & segment validation | Negative | needs_client_input | p.459 | 1 |  | [TD-TC-010026.json](data_element_validation/test_data/TD-TC-010026.json) |
| TC-010027 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Key | Data element & segment validation | Boundary | needs_client_input | p.459 | 1 |  | [TD-TC-010027.json](data_element_validation/test_data/TD-TC-010027.json) |
| TC-010028 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Key | Data element & segment validation | Negative | needs_client_input | p.459 | 1 |  | [TD-TC-010028.json](data_element_validation/test_data/TD-TC-010028.json) |
| TC-010029 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Key | Data element & segment validation | Negative | needs_client_input | p.459 | 1 |  | [TD-TC-010029.json](data_element_validation/test_data/TD-TC-010029.json) |
| TC-010030 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Seg | Data element & segment validation | Negative | needs_client_input | p.406 | 1 |  | [TD-TC-010030.json](data_element_validation/test_data/TD-TC-010030.json) |
| TC-010031 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – TransArmor Load Data Segment: Seg | Data element & segment validation | Negative | needs_client_input | p.406 | 1 |  | [TD-TC-010031.json](data_element_validation/test_data/TD-TC-010031.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Segment 118 – Proprietary Data Load Segment @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-010032 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Se | Data element & segment validation | Negative | needs_client_input | p.408 | 1 |  | [TD-TC-010032.json](data_element_validation/test_data/TD-TC-010032.json) |
| TC-010033 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Se | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-010033.json](data_element_validation/test_data/TD-TC-010033.json) |
| TC-010034 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Se | Data element & segment validation | Boundary | needs_client_input | p.409 | 1 |  | [TD-TC-010034.json](data_element_validation/test_data/TD-TC-010034.json) |
| TC-010035 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Se | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-010035.json](data_element_validation/test_data/TD-TC-010035.json) |
| TC-010036 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Re | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-010036.json](data_element_validation/test_data/TD-TC-010036.json) |
| TC-010037 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Se | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-010037.json](data_element_validation/test_data/TD-TC-010037.json) |
| TC-010038 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Se | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-010038.json](data_element_validation/test_data/TD-TC-010038.json) |
| TC-010039 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Se | Data element & segment validation | Boundary | needs_client_input | p.409 | 1 |  | [TD-TC-010039.json](data_element_validation/test_data/TD-TC-010039.json) |
| TC-010040 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Se | Data element & segment validation | Boundary | needs_client_input | p.409 | 1 |  | [TD-TC-010040.json](data_element_validation/test_data/TD-TC-010040.json) |
| TC-010041 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: In | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010041.json](data_element_validation/test_data/TD-TC-010041.json) |
| TC-010042 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: In | Data element & segment validation | Boundary | needs_client_input | p.386 | 1 |  | [TD-TC-010042.json](data_element_validation/test_data/TD-TC-010042.json) |
| TC-010043 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: In | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010043.json](data_element_validation/test_data/TD-TC-010043.json) |
| TC-010044 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Re | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010044.json](data_element_validation/test_data/TD-TC-010044.json) |
| TC-010045 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: In | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010045.json](data_element_validation/test_data/TD-TC-010045.json) |
| TC-010046 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Te | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010046.json](data_element_validation/test_data/TD-TC-010046.json) |
| TC-010047 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Te | Data element & segment validation | Boundary | needs_client_input | p.417 | 1 |  | [TD-TC-010047.json](data_element_validation/test_data/TD-TC-010047.json) |
| TC-010048 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Te | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010048.json](data_element_validation/test_data/TD-TC-010048.json) |
| TC-010049 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Re | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010049.json](data_element_validation/test_data/TD-TC-010049.json) |
| TC-010050 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Pr | Data element & segment validation | Negative | needs_client_input | p.400 | 1 |  | [TD-TC-010050.json](data_element_validation/test_data/TD-TC-010050.json) |
| TC-010051 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Pr | Data element & segment validation | Negative | needs_client_input | p.400 | 1 |  | [TD-TC-010051.json](data_element_validation/test_data/TD-TC-010051.json) |
| TC-010052 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Re | Data element & segment validation | Negative | needs_client_input | p.400 | 1 |  | [TD-TC-010052.json](data_element_validation/test_data/TD-TC-010052.json) |
| TC-010053 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Pr | Data element & segment validation | Negative | needs_client_input | p.475 | 1 |  | [TD-TC-010053.json](data_element_validation/test_data/TD-TC-010053.json) |
| TC-010054 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Pr | Data element & segment validation | Boundary | needs_client_input | p.475 | 1 |  | [TD-TC-010054.json](data_element_validation/test_data/TD-TC-010054.json) |
| TC-010055 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Pr | Data element & segment validation | Negative | needs_client_input | p.475 | 1 |  | [TD-TC-010055.json](data_element_validation/test_data/TD-TC-010055.json) |
| TC-010056 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Re | Data element & segment validation | Negative | needs_client_input | p.475 | 1 |  | [TD-TC-010056.json](data_element_validation/test_data/TD-TC-010056.json) |
| TC-010057 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Pr | Data element & segment validation | Negative | needs_client_input | p.475 | 1 |  | [TD-TC-010057.json](data_element_validation/test_data/TD-TC-010057.json) |
| TC-010058 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Pr | Data element & segment validation | Negative | needs_client_input | p.475 | 1 |  | [TD-TC-010058.json](data_element_validation/test_data/TD-TC-010058.json) |
| TC-010059 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: De | Data element & segment validation | Negative | needs_client_input | p.472 | 1 |  | [TD-TC-010059.json](data_element_validation/test_data/TD-TC-010059.json) |
| TC-010060 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: De | Data element & segment validation | Boundary | needs_client_input | p.472 | 1 |  | [TD-TC-010060.json](data_element_validation/test_data/TD-TC-010060.json) |
| TC-010061 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: De | Data element & segment validation | Negative | needs_client_input | p.472 | 1 |  | [TD-TC-010061.json](data_element_validation/test_data/TD-TC-010061.json) |
| TC-010062 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Re | Data element & segment validation | Negative | needs_client_input | p.472 | 1 |  | [TD-TC-010062.json](data_element_validation/test_data/TD-TC-010062.json) |
| TC-010063 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: De | Data element & segment validation | Negative | needs_client_input | p.472 | 1 |  | [TD-TC-010063.json](data_element_validation/test_data/TD-TC-010063.json) |
| TC-010064 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Ca | Data element & segment validation | Negative | needs_client_input | p.472 | 1 |  | [TD-TC-010064.json](data_element_validation/test_data/TD-TC-010064.json) |
| TC-010065 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Ca | Data element & segment validation | Boundary | needs_client_input | p.472 | 1 |  | [TD-TC-010065.json](data_element_validation/test_data/TD-TC-010065.json) |
| TC-010066 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Ca | Data element & segment validation | Negative | needs_client_input | p.472 | 1 |  | [TD-TC-010066.json](data_element_validation/test_data/TD-TC-010066.json) |
| TC-010067 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Re | Data element & segment validation | Negative | needs_client_input | p.472 | 1 |  | [TD-TC-010067.json](data_element_validation/test_data/TD-TC-010067.json) |
| TC-010068 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Ca | Data element & segment validation | Negative | needs_client_input | p.472 | 1 |  | [TD-TC-010068.json](data_element_validation/test_data/TD-TC-010068.json) |
| TC-010069 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Ca | Data element & segment validation | Negative | needs_client_input | p.471 | 1 |  | [TD-TC-010069.json](data_element_validation/test_data/TD-TC-010069.json) |
| TC-010070 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Ca | Data element & segment validation | Boundary | needs_client_input | p.471 | 1 |  | [TD-TC-010070.json](data_element_validation/test_data/TD-TC-010070.json) |
| TC-010071 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Ca | Data element & segment validation | Negative | needs_client_input | p.471 | 1 |  | [TD-TC-010071.json](data_element_validation/test_data/TD-TC-010071.json) |
| TC-010072 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Re | Data element & segment validation | Negative | needs_client_input | p.471 | 1 |  | [TD-TC-010072.json](data_element_validation/test_data/TD-TC-010072.json) |
| TC-010073 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Ca | Data element & segment validation | Negative | needs_client_input | p.471 | 1 |  | [TD-TC-010073.json](data_element_validation/test_data/TD-TC-010073.json) |
| TC-010074 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Ca | Data element & segment validation | Negative | needs_client_input | p.471 | 1 |  | [TD-TC-010074.json](data_element_validation/test_data/TD-TC-010074.json) |
| TC-010075 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Lo | Data element & segment validation | Negative | needs_client_input | p.473 | 1 |  | [TD-TC-010075.json](data_element_validation/test_data/TD-TC-010075.json) |
| TC-010076 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Lo | Data element & segment validation | Boundary | needs_client_input | p.473 | 1 |  | [TD-TC-010076.json](data_element_validation/test_data/TD-TC-010076.json) |
| TC-010077 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Lo | Data element & segment validation | Negative | needs_client_input | p.473 | 1 |  | [TD-TC-010077.json](data_element_validation/test_data/TD-TC-010077.json) |
| TC-010078 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Re | Data element & segment validation | Negative | needs_client_input | p.473 | 1 |  | [TD-TC-010078.json](data_element_validation/test_data/TD-TC-010078.json) |
| TC-010079 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Lo | Data element & segment validation | Negative | needs_client_input | p.473 | 1 |  | [TD-TC-010079.json](data_element_validation/test_data/TD-TC-010079.json) |
| TC-010080 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Ho | Data element & segment validation | Negative | needs_client_input | p.473 | 1 |  | [TD-TC-010080.json](data_element_validation/test_data/TD-TC-010080.json) |
| TC-010081 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Ho | Data element & segment validation | Boundary | needs_client_input | p.473 | 1 |  | [TD-TC-010081.json](data_element_validation/test_data/TD-TC-010081.json) |
| TC-010082 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Ho | Data element & segment validation | Negative | needs_client_input | p.473 | 1 |  | [TD-TC-010082.json](data_element_validation/test_data/TD-TC-010082.json) |
| TC-010083 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Re | Data element & segment validation | Negative | needs_client_input | p.473 | 1 |  | [TD-TC-010083.json](data_element_validation/test_data/TD-TC-010083.json) |
| TC-010084 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Ho | Data element & segment validation | Negative | needs_client_input | p.473 | 1 |  | [TD-TC-010084.json](data_element_validation/test_data/TD-TC-010084.json) |
| TC-010085 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Bl | Data element & segment validation | Negative | needs_client_input | p.370 | 1 |  | [TD-TC-010085.json](data_element_validation/test_data/TD-TC-010085.json) |
| TC-010086 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Bl | Data element & segment validation | Boundary | needs_client_input | p.370 | 1 |  | [TD-TC-010086.json](data_element_validation/test_data/TD-TC-010086.json) |
| TC-010087 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Bl | Data element & segment validation | Negative | needs_client_input | p.370 | 1 |  | [TD-TC-010087.json](data_element_validation/test_data/TD-TC-010087.json) |
| TC-010088 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Bl | Data element & segment validation | Negative | needs_client_input | p.370 | 1 |  | [TD-TC-010088.json](data_element_validation/test_data/TD-TC-010088.json) |
| TC-010089 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Bl | Data element & segment validation | Negative | needs_client_input | p.370 | 1 |  | [TD-TC-010089.json](data_element_validation/test_data/TD-TC-010089.json) |
| TC-010090 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Se | Data element & segment validation | Negative | needs_client_input | p.406 | 1 |  | [TD-TC-010090.json](data_element_validation/test_data/TD-TC-010090.json) |
| TC-010091 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Proprietary Data Load Segment: Se | Data element & segment validation | Negative | needs_client_input | p.406 | 1 |  | [TD-TC-010091.json](data_element_validation/test_data/TD-TC-010091.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Segment 119 – Totals with Proprietary Data Load Data Segment @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-010092 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.408 | 1 |  | [TD-TC-010092.json](data_element_validation/test_data/TD-TC-010092.json) |
| TC-010093 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010093.json](data_element_validation/test_data/TD-TC-010093.json) |
| TC-010094 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Boundary | needs_client_input | p.386 | 1 |  | [TD-TC-010094.json](data_element_validation/test_data/TD-TC-010094.json) |
| TC-010095 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010095.json](data_element_validation/test_data/TD-TC-010095.json) |
| TC-010096 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010096.json](data_element_validation/test_data/TD-TC-010096.json) |
| TC-010097 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010097.json](data_element_validation/test_data/TD-TC-010097.json) |
| TC-010098 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010098.json](data_element_validation/test_data/TD-TC-010098.json) |
| TC-010099 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Boundary | needs_client_input | p.417 | 1 |  | [TD-TC-010099.json](data_element_validation/test_data/TD-TC-010099.json) |
| TC-010100 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010100.json](data_element_validation/test_data/TD-TC-010100.json) |
| TC-010101 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010101.json](data_element_validation/test_data/TD-TC-010101.json) |
| TC-010102 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.400 | 1 |  | [TD-TC-010102.json](data_element_validation/test_data/TD-TC-010102.json) |
| TC-010103 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.381 | 1 |  | [TD-TC-010103.json](data_element_validation/test_data/TD-TC-010103.json) |
| TC-010104 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Boundary | needs_client_input | p.381 | 1 |  | [TD-TC-010104.json](data_element_validation/test_data/TD-TC-010104.json) |
| TC-010105 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.381 | 1 |  | [TD-TC-010105.json](data_element_validation/test_data/TD-TC-010105.json) |
| TC-010106 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.381 | 1 |  | [TD-TC-010106.json](data_element_validation/test_data/TD-TC-010106.json) |
| TC-010107 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.396 | 1 |  | [TD-TC-010107.json](data_element_validation/test_data/TD-TC-010107.json) |
| TC-010108 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Boundary | needs_client_input | p.396 | 1 |  | [TD-TC-010108.json](data_element_validation/test_data/TD-TC-010108.json) |
| TC-010109 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.396 | 1 |  | [TD-TC-010109.json](data_element_validation/test_data/TD-TC-010109.json) |
| TC-010110 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.419 | 1 |  | [TD-TC-010110.json](data_element_validation/test_data/TD-TC-010110.json) |
| TC-010111 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Boundary | needs_client_input | p.419 | 1 |  | [TD-TC-010111.json](data_element_validation/test_data/TD-TC-010111.json) |
| TC-010112 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.419 | 1 |  | [TD-TC-010112.json](data_element_validation/test_data/TD-TC-010112.json) |
| TC-010113 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.419 | 1 |  | [TD-TC-010113.json](data_element_validation/test_data/TD-TC-010113.json) |
| TC-010114 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.419 | 1 |  | [TD-TC-010114.json](data_element_validation/test_data/TD-TC-010114.json) |
| TC-010115 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.419 | 1 |  | [TD-TC-010115.json](data_element_validation/test_data/TD-TC-010115.json) |
| TC-010116 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.419 | 1 |  | [TD-TC-010116.json](data_element_validation/test_data/TD-TC-010116.json) |
| TC-010117 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010117.json](data_element_validation/test_data/TD-TC-010117.json) |
| TC-010118 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Boundary | needs_client_input | p.386 | 1 |  | [TD-TC-010118.json](data_element_validation/test_data/TD-TC-010118.json) |
| TC-010119 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010119.json](data_element_validation/test_data/TD-TC-010119.json) |
| TC-010120 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010120.json](data_element_validation/test_data/TD-TC-010120.json) |
| TC-010121 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.414 | 1 |  | [TD-TC-010121.json](data_element_validation/test_data/TD-TC-010121.json) |
| TC-010122 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Boundary | needs_client_input | p.414 | 1 |  | [TD-TC-010122.json](data_element_validation/test_data/TD-TC-010122.json) |
| TC-010123 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.414 | 1 |  | [TD-TC-010123.json](data_element_validation/test_data/TD-TC-010123.json) |
| TC-010124 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.414 | 1 |  | [TD-TC-010124.json](data_element_validation/test_data/TD-TC-010124.json) |
| TC-010125 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.414 | 1 |  | [TD-TC-010125.json](data_element_validation/test_data/TD-TC-010125.json) |
| TC-010126 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.384 | 1 |  | [TD-TC-010126.json](data_element_validation/test_data/TD-TC-010126.json) |
| TC-010127 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Boundary | needs_client_input | p.384 | 1 |  | [TD-TC-010127.json](data_element_validation/test_data/TD-TC-010127.json) |
| TC-010128 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.384 | 1 |  | [TD-TC-010128.json](data_element_validation/test_data/TD-TC-010128.json) |
| TC-010129 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.384 | 1 |  | [TD-TC-010129.json](data_element_validation/test_data/TD-TC-010129.json) |
| TC-010130 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.384 | 1 |  | [TD-TC-010130.json](data_element_validation/test_data/TD-TC-010130.json) |
| TC-010131 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-010131.json](data_element_validation/test_data/TD-TC-010131.json) |
| TC-010132 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Boundary | needs_client_input | p.409 | 1 |  | [TD-TC-010132.json](data_element_validation/test_data/TD-TC-010132.json) |
| TC-010133 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-010133.json](data_element_validation/test_data/TD-TC-010133.json) |
| TC-010134 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-010134.json](data_element_validation/test_data/TD-TC-010134.json) |
| TC-010135 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-010135.json](data_element_validation/test_data/TD-TC-010135.json) |
| TC-010136 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-010136.json](data_element_validation/test_data/TD-TC-010136.json) |
| TC-010137 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Boundary | needs_client_input | p.409 | 1 |  | [TD-TC-010137.json](data_element_validation/test_data/TD-TC-010137.json) |
| TC-010138 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Boundary | needs_client_input | p.409 | 1 |  | [TD-TC-010138.json](data_element_validation/test_data/TD-TC-010138.json) |
| TC-010139 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.472 | 1 |  | [TD-TC-010139.json](data_element_validation/test_data/TD-TC-010139.json) |
| TC-010140 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Boundary | needs_client_input | p.472 | 1 |  | [TD-TC-010140.json](data_element_validation/test_data/TD-TC-010140.json) |
| TC-010141 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.472 | 1 |  | [TD-TC-010141.json](data_element_validation/test_data/TD-TC-010141.json) |
| TC-010142 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.472 | 1 |  | [TD-TC-010142.json](data_element_validation/test_data/TD-TC-010142.json) |
| TC-010143 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.472 | 1 |  | [TD-TC-010143.json](data_element_validation/test_data/TD-TC-010143.json) |
| TC-010144 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.473 | 1 |  | [TD-TC-010144.json](data_element_validation/test_data/TD-TC-010144.json) |
| TC-010145 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Boundary | needs_client_input | p.473 | 1 |  | [TD-TC-010145.json](data_element_validation/test_data/TD-TC-010145.json) |
| TC-010146 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.473 | 1 |  | [TD-TC-010146.json](data_element_validation/test_data/TD-TC-010146.json) |
| TC-010147 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.473 | 1 |  | [TD-TC-010147.json](data_element_validation/test_data/TD-TC-010147.json) |
| TC-010148 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.473 | 1 |  | [TD-TC-010148.json](data_element_validation/test_data/TD-TC-010148.json) |
| TC-010149 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.376 | 1 |  | [TD-TC-010149.json](data_element_validation/test_data/TD-TC-010149.json) |
| TC-010150 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Boundary | needs_client_input | p.376 | 1 |  | [TD-TC-010150.json](data_element_validation/test_data/TD-TC-010150.json) |
| TC-010151 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.376 | 1 |  | [TD-TC-010151.json](data_element_validation/test_data/TD-TC-010151.json) |
| TC-010152 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.376 | 1 |  | [TD-TC-010152.json](data_element_validation/test_data/TD-TC-010152.json) |
| TC-010153 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010153.json](data_element_validation/test_data/TD-TC-010153.json) |
| TC-010154 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Boundary | needs_client_input | p.386 | 1 |  | [TD-TC-010154.json](data_element_validation/test_data/TD-TC-010154.json) |
| TC-010155 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010155.json](data_element_validation/test_data/TD-TC-010155.json) |
| TC-010156 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010156.json](data_element_validation/test_data/TD-TC-010156.json) |
| TC-010157 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010157.json](data_element_validation/test_data/TD-TC-010157.json) |
| TC-010158 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Boundary | needs_client_input | p.386 | 1 |  | [TD-TC-010158.json](data_element_validation/test_data/TD-TC-010158.json) |
| TC-010159 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Boundary | needs_client_input | p.386 | 1 |  | [TD-TC-010159.json](data_element_validation/test_data/TD-TC-010159.json) |
| TC-010160 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.372 | 1 |  | [TD-TC-010160.json](data_element_validation/test_data/TD-TC-010160.json) |
| TC-010161 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Boundary | needs_client_input | p.372 | 1 |  | [TD-TC-010161.json](data_element_validation/test_data/TD-TC-010161.json) |
| TC-010162 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.372 | 1 |  | [TD-TC-010162.json](data_element_validation/test_data/TD-TC-010162.json) |
| TC-010163 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.372 | 1 |  | [TD-TC-010163.json](data_element_validation/test_data/TD-TC-010163.json) |
| TC-010164 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.372 | 1 |  | [TD-TC-010164.json](data_element_validation/test_data/TD-TC-010164.json) |
| TC-010165 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.372 | 1 |  | [TD-TC-010165.json](data_element_validation/test_data/TD-TC-010165.json) |
| TC-010166 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.375 | 1 |  | [TD-TC-010166.json](data_element_validation/test_data/TD-TC-010166.json) |
| TC-010167 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Boundary | needs_client_input | p.375 | 1 |  | [TD-TC-010167.json](data_element_validation/test_data/TD-TC-010167.json) |
| TC-010168 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.375 | 1 |  | [TD-TC-010168.json](data_element_validation/test_data/TD-TC-010168.json) |
| TC-010169 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.375 | 1 |  | [TD-TC-010169.json](data_element_validation/test_data/TD-TC-010169.json) |
| TC-010170 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.375 | 1 |  | [TD-TC-010170.json](data_element_validation/test_data/TD-TC-010170.json) |
| TC-010171 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.375 | 1 |  | [TD-TC-010171.json](data_element_validation/test_data/TD-TC-010171.json) |
| TC-010172 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Boundary | needs_client_input | p.375 | 1 |  | [TD-TC-010172.json](data_element_validation/test_data/TD-TC-010172.json) |
| TC-010173 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Boundary | needs_client_input | p.375 | 1 |  | [TD-TC-010173.json](data_element_validation/test_data/TD-TC-010173.json) |
| TC-010174 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.374 | 1 |  | [TD-TC-010174.json](data_element_validation/test_data/TD-TC-010174.json) |
| TC-010175 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Boundary | needs_client_input | p.374 | 1 |  | [TD-TC-010175.json](data_element_validation/test_data/TD-TC-010175.json) |
| TC-010176 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.374 | 1 |  | [TD-TC-010176.json](data_element_validation/test_data/TD-TC-010176.json) |
| TC-010177 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.374 | 1 |  | [TD-TC-010177.json](data_element_validation/test_data/TD-TC-010177.json) |
| TC-010178 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.374 | 1 |  | [TD-TC-010178.json](data_element_validation/test_data/TD-TC-010178.json) |
| TC-010179 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Boundary | needs_client_input | p.374 | 1 |  | [TD-TC-010179.json](data_element_validation/test_data/TD-TC-010179.json) |
| TC-010180 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Boundary | needs_client_input | p.374 | 1 |  | [TD-TC-010180.json](data_element_validation/test_data/TD-TC-010180.json) |
| TC-010181 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.406 | 1 |  | [TD-TC-010181.json](data_element_validation/test_data/TD-TC-010181.json) |
| TC-010182 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – Totals with Proprietary Data Load | Data element & segment validation | Negative | needs_client_input | p.406 | 1 |  | [TD-TC-010182.json](data_element_validation/test_data/TD-TC-010182.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Segment 123 – NFC Payment Tokenization Data Segment @ General
- Status: valid; context status: None
- **No test cases** (see coverage/composition_gaps.csv)

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Segment 130 – EMV Request Data Segment @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-010183 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: Segment | Data element & segment validation | Negative | needs_client_input | p.408 | 1 |  | [TD-TC-010183.json](data_element_validation/test_data/TD-TC-010183.json) |
| TC-010184 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: CA Publ | Data element & segment validation | Negative | needs_client_input | p.476 | 1 |  | [TD-TC-010184.json](data_element_validation/test_data/TD-TC-010184.json) |
| TC-010185 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: CA Publ | Data element & segment validation | Boundary | needs_client_input | p.476 | 1 |  | [TD-TC-010185.json](data_element_validation/test_data/TD-TC-010185.json) |
| TC-010186 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: CA Publ | Data element & segment validation | Negative | needs_client_input | p.476 | 1 |  | [TD-TC-010186.json](data_element_validation/test_data/TD-TC-010186.json) |
| TC-010187 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: CA Publ | Data element & segment validation | Negative | needs_client_input | p.476 | 1 |  | [TD-TC-010187.json](data_element_validation/test_data/TD-TC-010187.json) |
| TC-010188 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: EMV Car | Data element & segment validation | Negative | needs_client_input | p.477 | 1 |  | [TD-TC-010188.json](data_element_validation/test_data/TD-TC-010188.json) |
| TC-010189 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: EMV Car | Data element & segment validation | Boundary | needs_client_input | p.477 | 1 |  | [TD-TC-010189.json](data_element_validation/test_data/TD-TC-010189.json) |
| TC-010190 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: EMV Car | Data element & segment validation | Negative | needs_client_input | p.477 | 1 |  | [TD-TC-010190.json](data_element_validation/test_data/TD-TC-010190.json) |
| TC-010191 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: EMV Car | Data element & segment validation | Negative | needs_client_input | p.477 | 1 |  | [TD-TC-010191.json](data_element_validation/test_data/TD-TC-010191.json) |
| TC-010192 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: EMV Car | Data element & segment validation | Negative | needs_client_input | p.477 | 1 |  | [TD-TC-010192.json](data_element_validation/test_data/TD-TC-010192.json) |
| TC-010193 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: EMV Chi | Data element & segment validation | Negative | needs_client_input | p.477 | 1 |  | [TD-TC-010193.json](data_element_validation/test_data/TD-TC-010193.json) |
| TC-010194 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: EMV Chi | Data element & segment validation | Boundary | needs_client_input | p.477 | 1 |  | [TD-TC-010194.json](data_element_validation/test_data/TD-TC-010194.json) |
| TC-010195 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: EMV Chi | Data element & segment validation | Negative | needs_client_input | p.477 | 1 |  | [TD-TC-010195.json](data_element_validation/test_data/TD-TC-010195.json) |
| TC-010196 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: Require | Data element & segment validation | Negative | needs_client_input | p.477 | 1 |  | [TD-TC-010196.json](data_element_validation/test_data/TD-TC-010196.json) |
| TC-010197 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: EMV Chi | Data element & segment validation | Negative | needs_client_input | p.477 | 1 |  | [TD-TC-010197.json](data_element_validation/test_data/TD-TC-010197.json) |
| TC-010198 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: EMV Chi | Data element & segment validation | Boundary | needs_client_input | p.477 | 1 |  | [TD-TC-010198.json](data_element_validation/test_data/TD-TC-010198.json) |
| TC-010199 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: EMV Chi | Data element & segment validation | Boundary | needs_client_input | p.477 | 1 |  | [TD-TC-010199.json](data_element_validation/test_data/TD-TC-010199.json) |
| TC-010200 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: EMV Chi | Data element & segment validation | Negative | needs_client_input | p.478 | 1 |  | [TD-TC-010200.json](data_element_validation/test_data/TD-TC-010200.json) |
| TC-010201 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: Require | Data element & segment validation | Negative | needs_client_input | p.478 | 1 |  | [TD-TC-010201.json](data_element_validation/test_data/TD-TC-010201.json) |
| TC-010202 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: EMV Add | Data element & segment validation | Negative | needs_client_input | p.479 | 1 |  | [TD-TC-010202.json](data_element_validation/test_data/TD-TC-010202.json) |
| TC-010203 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: EMV Add | Data element & segment validation | Boundary | needs_client_input | p.479 | 1 |  | [TD-TC-010203.json](data_element_validation/test_data/TD-TC-010203.json) |
| TC-010204 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: EMV Add | Data element & segment validation | Negative | needs_client_input | p.479 | 1 |  | [TD-TC-010204.json](data_element_validation/test_data/TD-TC-010204.json) |
| TC-010205 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: Require | Data element & segment validation | Negative | needs_client_input | p.479 | 1 |  | [TD-TC-010205.json](data_element_validation/test_data/TD-TC-010205.json) |
| TC-010206 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: EMV Add | Data element & segment validation | Negative | needs_client_input | p.479 | 1 |  | [TD-TC-010206.json](data_element_validation/test_data/TD-TC-010206.json) |
| TC-010207 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: EMV Add | Data element & segment validation | Negative | needs_client_input | p.480 | 1 |  | [TD-TC-010207.json](data_element_validation/test_data/TD-TC-010207.json) |
| TC-010208 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: EMV Add | Data element & segment validation | Boundary | needs_client_input | p.480 | 1 |  | [TD-TC-010208.json](data_element_validation/test_data/TD-TC-010208.json) |
| TC-010209 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: EMV Add | Data element & segment validation | Negative | needs_client_input | p.480 | 1 |  | [TD-TC-010209.json](data_element_validation/test_data/TD-TC-010209.json) |
| TC-010210 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: Require | Data element & segment validation | Negative | needs_client_input | p.480 | 1 |  | [TD-TC-010210.json](data_element_validation/test_data/TD-TC-010210.json) |
| TC-010211 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: EMV Add | Data element & segment validation | Negative | needs_client_input | p.480 | 1 |  | [TD-TC-010211.json](data_element_validation/test_data/TD-TC-010211.json) |
| TC-010212 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: EMV Add | Data element & segment validation | Negative | needs_client_input | p.480 | 1 |  | [TD-TC-010212.json](data_element_validation/test_data/TD-TC-010212.json) |
| TC-010213 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: EMV Add | Data element & segment validation | Negative | needs_client_input | p.480 | 1 |  | [TD-TC-010213.json](data_element_validation/test_data/TD-TC-010213.json) |
| TC-010214 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: EMV Add | Data element & segment validation | Boundary | needs_client_input | p.480 | 1 |  | [TD-TC-010214.json](data_element_validation/test_data/TD-TC-010214.json) |
| TC-010215 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: EMV Add | Data element & segment validation | Boundary | needs_client_input | p.480 | 1 |  | [TD-TC-010215.json](data_element_validation/test_data/TD-TC-010215.json) |
| TC-010216 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: Additio | Data element & segment validation | Negative | needs_client_input | p.436 | 1 |  | [TD-TC-010216.json](data_element_validation/test_data/TD-TC-010216.json) |
| TC-010217 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: Additio | Data element & segment validation | Boundary | needs_client_input | p.436 | 1 |  | [TD-TC-010217.json](data_element_validation/test_data/TD-TC-010217.json) |
| TC-010218 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: Additio | Data element & segment validation | Negative | needs_client_input | p.436 | 1 |  | [TD-TC-010218.json](data_element_validation/test_data/TD-TC-010218.json) |
| TC-010219 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: Require | Data element & segment validation | Negative | needs_client_input | p.436 | 1 |  | [TD-TC-010219.json](data_element_validation/test_data/TD-TC-010219.json) |
| TC-010220 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: Segment | Data element & segment validation | Negative | needs_client_input | p.406 | 1 |  | [TD-TC-010220.json](data_element_validation/test_data/TD-TC-010220.json) |
| TC-010221 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: Segment | Data element & segment validation | Negative | needs_client_input | p.406 | 1 |  | [TD-TC-010221.json](data_element_validation/test_data/TD-TC-010221.json) |
| TC-010222 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: EMV Chi | Data element & segment validation | Negative | needs_client_input | p.477 | 1 |  | [TD-TC-010222.json](data_element_validation/test_data/TD-TC-010222.json) |
| TC-010223 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: Require | Data element & segment validation | Negative | needs_client_input | p.477 | 1 |  | [TD-TC-010223.json](data_element_validation/test_data/TD-TC-010223.json) |
| TC-010224 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: Require | Data element & segment validation | Negative | needs_client_input | p.477 | 1 |  | [TD-TC-010224.json](data_element_validation/test_data/TD-TC-010224.json) |
| TC-010225 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: Require | Data element & segment validation | Negative | needs_client_input | p.477 | 1 |  | [TD-TC-010225.json](data_element_validation/test_data/TD-TC-010225.json) |
| TC-010226 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: Require | Data element & segment validation | Negative | needs_client_input | p.478 | 1 |  | [TD-TC-010226.json](data_element_validation/test_data/TD-TC-010226.json) |
| TC-010227 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: Require | Data element & segment validation | Negative | needs_client_input | p.478 | 1 |  | [TD-TC-010227.json](data_element_validation/test_data/TD-TC-010227.json) |
| TC-010228 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: Require | Data element & segment validation | Negative | needs_client_input | p.478 | 1 |  | [TD-TC-010228.json](data_element_validation/test_data/TD-TC-010228.json) |
| TC-010229 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: Require | Data element & segment validation | Negative | needs_client_input | p.479 | 1 |  | [TD-TC-010229.json](data_element_validation/test_data/TD-TC-010229.json) |
| TC-010230 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: Require | Data element & segment validation | Negative | needs_client_input | p.479 | 1 |  | [TD-TC-010230.json](data_element_validation/test_data/TD-TC-010230.json) |
| TC-010231 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: Require | Data element & segment validation | Negative | needs_client_input | p.479 | 1 |  | [TD-TC-010231.json](data_element_validation/test_data/TD-TC-010231.json) |
| TC-010232 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: Require | Data element & segment validation | Negative | needs_client_input | p.480 | 1 |  | [TD-TC-010232.json](data_element_validation/test_data/TD-TC-010232.json) |
| TC-010233 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: Require | Data element & segment validation | Negative | needs_client_input | p.480 | 1 |  | [TD-TC-010233.json](data_element_validation/test_data/TD-TC-010233.json) |
| TC-010234 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: Require | Data element & segment validation | Negative | needs_client_input | p.480 | 1 |  | [TD-TC-010234.json](data_element_validation/test_data/TD-TC-010234.json) |
| TC-010235 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: Require | Data element & segment validation | Negative | needs_client_input | p.436 | 1 |  | [TD-TC-010235.json](data_element_validation/test_data/TD-TC-010235.json) |
| TC-010236 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: Require | Data element & segment validation | Negative | needs_client_input | p.436 | 1 |  | [TD-TC-010236.json](data_element_validation/test_data/TD-TC-010236.json) |
| TC-010237 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: Require | Data element & segment validation | Negative | needs_client_input | p.436 | 1 |  | [TD-TC-010237.json](data_element_validation/test_data/TD-TC-010237.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Segment 132 – CA Public Key File Data Segment @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-010238 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Negative | needs_client_input | p.408 | 1 |  | [TD-TC-010238.json](data_element_validation/test_data/TD-TC-010238.json) |
| TC-010239 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-010239.json](data_element_validation/test_data/TD-TC-010239.json) |
| TC-010240 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Boundary | needs_client_input | p.409 | 1 |  | [TD-TC-010240.json](data_element_validation/test_data/TD-TC-010240.json) |
| TC-010241 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-010241.json](data_element_validation/test_data/TD-TC-010241.json) |
| TC-010242 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-010242.json](data_element_validation/test_data/TD-TC-010242.json) |
| TC-010243 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-010243.json](data_element_validation/test_data/TD-TC-010243.json) |
| TC-010244 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-010244.json](data_element_validation/test_data/TD-TC-010244.json) |
| TC-010245 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Boundary | needs_client_input | p.409 | 1 |  | [TD-TC-010245.json](data_element_validation/test_data/TD-TC-010245.json) |
| TC-010246 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Boundary | needs_client_input | p.409 | 1 |  | [TD-TC-010246.json](data_element_validation/test_data/TD-TC-010246.json) |
| TC-010247 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010247.json](data_element_validation/test_data/TD-TC-010247.json) |
| TC-010248 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Boundary | needs_client_input | p.417 | 1 |  | [TD-TC-010248.json](data_element_validation/test_data/TD-TC-010248.json) |
| TC-010249 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010249.json](data_element_validation/test_data/TD-TC-010249.json) |
| TC-010250 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010250.json](data_element_validation/test_data/TD-TC-010250.json) |
| TC-010251 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Negative | needs_client_input | p.388 | 1 |  | [TD-TC-010251.json](data_element_validation/test_data/TD-TC-010251.json) |
| TC-010252 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010252.json](data_element_validation/test_data/TD-TC-010252.json) |
| TC-010253 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Boundary | needs_client_input | p.386 | 1 |  | [TD-TC-010253.json](data_element_validation/test_data/TD-TC-010253.json) |
| TC-010254 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010254.json](data_element_validation/test_data/TD-TC-010254.json) |
| TC-010255 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010255.json](data_element_validation/test_data/TD-TC-010255.json) |
| TC-010256 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Negative | needs_client_input | p.414 | 1 |  | [TD-TC-010256.json](data_element_validation/test_data/TD-TC-010256.json) |
| TC-010257 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Boundary | needs_client_input | p.414 | 1 |  | [TD-TC-010257.json](data_element_validation/test_data/TD-TC-010257.json) |
| TC-010258 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Negative | needs_client_input | p.414 | 1 |  | [TD-TC-010258.json](data_element_validation/test_data/TD-TC-010258.json) |
| TC-010259 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Negative | needs_client_input | p.414 | 1 |  | [TD-TC-010259.json](data_element_validation/test_data/TD-TC-010259.json) |
| TC-010260 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Negative | needs_client_input | p.414 | 1 |  | [TD-TC-010260.json](data_element_validation/test_data/TD-TC-010260.json) |
| TC-010261 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Negative | needs_client_input | p.384 | 1 |  | [TD-TC-010261.json](data_element_validation/test_data/TD-TC-010261.json) |
| TC-010262 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Boundary | needs_client_input | p.384 | 1 |  | [TD-TC-010262.json](data_element_validation/test_data/TD-TC-010262.json) |
| TC-010263 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Negative | needs_client_input | p.384 | 1 |  | [TD-TC-010263.json](data_element_validation/test_data/TD-TC-010263.json) |
| TC-010264 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Negative | needs_client_input | p.384 | 1 |  | [TD-TC-010264.json](data_element_validation/test_data/TD-TC-010264.json) |
| TC-010265 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Negative | needs_client_input | p.384 | 1 |  | [TD-TC-010265.json](data_element_validation/test_data/TD-TC-010265.json) |
| TC-010266 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Negative | needs_client_input | p.476 | 1 |  | [TD-TC-010266.json](data_element_validation/test_data/TD-TC-010266.json) |
| TC-010267 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Boundary | needs_client_input | p.476 | 1 |  | [TD-TC-010267.json](data_element_validation/test_data/TD-TC-010267.json) |
| TC-010268 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Negative | needs_client_input | p.476 | 1 |  | [TD-TC-010268.json](data_element_validation/test_data/TD-TC-010268.json) |
| TC-010269 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Negative | needs_client_input | p.476 | 1 |  | [TD-TC-010269.json](data_element_validation/test_data/TD-TC-010269.json) |
| TC-010270 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Negative | needs_client_input | p.476 | 1 |  | [TD-TC-010270.json](data_element_validation/test_data/TD-TC-010270.json) |
| TC-010271 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Negative | needs_client_input | p.370 | 1 |  | [TD-TC-010271.json](data_element_validation/test_data/TD-TC-010271.json) |
| TC-010272 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Boundary | needs_client_input | p.370 | 1 |  | [TD-TC-010272.json](data_element_validation/test_data/TD-TC-010272.json) |
| TC-010273 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Negative | needs_client_input | p.370 | 1 |  | [TD-TC-010273.json](data_element_validation/test_data/TD-TC-010273.json) |
| TC-010274 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Negative | needs_client_input | p.370 | 1 |  | [TD-TC-010274.json](data_element_validation/test_data/TD-TC-010274.json) |
| TC-010275 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Negative | needs_client_input | p.370 | 1 |  | [TD-TC-010275.json](data_element_validation/test_data/TD-TC-010275.json) |
| TC-010276 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Negative | needs_client_input | p.370 | 1 |  | [TD-TC-010276.json](data_element_validation/test_data/TD-TC-010276.json) |
| TC-010277 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Negative | needs_client_input | p.406 | 1 |  | [TD-TC-010277.json](data_element_validation/test_data/TD-TC-010277.json) |
| TC-010278 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment:  | Data element & segment validation | Negative | needs_client_input | p.406 | 1 |  | [TD-TC-010278.json](data_element_validation/test_data/TD-TC-010278.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Segment 135 – Moneris Data Segment (Request) @ General
- Status: valid; context status: None
- **No test cases** (see coverage/composition_gaps.csv)

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Segment 145 – Enhanced Fleet Request @ General
- Status: valid; context status: None
- **No test cases** (see coverage/composition_gaps.csv)

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Segment 151 – Request InComm OTC Market Basket Data @ General
- Status: valid; context status: None
- **No test cases** (see coverage/composition_gaps.csv)

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Segment 153 – Network Token Data Request @ General
- Status: valid; context status: None
- **No test cases** (see coverage/composition_gaps.csv)

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Segment 156 – EV Charging Data Segment @ General
- Status: valid; context status: None
- **No test cases** (see coverage/composition_gaps.csv)

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Software Load Request – Message fields @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-010314 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Software Load Request – Message fie | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010314.json](data_element_validation/test_data/TD-TC-010314.json) |
| TC-010315 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Software Load Request – Message fie | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010315.json](data_element_validation/test_data/TD-TC-010315.json) |
| TC-010316 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Software Load Request – Message fie | Data element & segment validation | Boundary | needs_client_input | p.417 | 1 |  | [TD-TC-010316.json](data_element_validation/test_data/TD-TC-010316.json) |
| TC-010317 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Software Load Request – Message fie | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010317.json](data_element_validation/test_data/TD-TC-010317.json) |
| TC-010318 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Software Load Request – Message fie | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010318.json](data_element_validation/test_data/TD-TC-010318.json) |
| TC-010319 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Software Load Request – Message fie | Data element & segment validation | Negative | needs_client_input | p.388 | 1 |  | [TD-TC-010319.json](data_element_validation/test_data/TD-TC-010319.json) |
| TC-010320 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Software Load Request – Message fie | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010320.json](data_element_validation/test_data/TD-TC-010320.json) |
| TC-010321 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Software Load Request – Message fie | Data element & segment validation | Boundary | needs_client_input | p.386 | 1 |  | [TD-TC-010321.json](data_element_validation/test_data/TD-TC-010321.json) |
| TC-010322 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Software Load Request – Message fie | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010322.json](data_element_validation/test_data/TD-TC-010322.json) |
| TC-010323 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Software Load Request – Message fie | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010323.json](data_element_validation/test_data/TD-TC-010323.json) |
| TC-010324 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Software Load Request – Message fie | Data element & segment validation | Negative | needs_client_input | p.414 | 1 |  | [TD-TC-010324.json](data_element_validation/test_data/TD-TC-010324.json) |
| TC-010325 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Software Load Request – Message fie | Data element & segment validation | Boundary | needs_client_input | p.414 | 1 |  | [TD-TC-010325.json](data_element_validation/test_data/TD-TC-010325.json) |
| TC-010326 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Software Load Request – Message fie | Data element & segment validation | Negative | needs_client_input | p.414 | 1 |  | [TD-TC-010326.json](data_element_validation/test_data/TD-TC-010326.json) |
| TC-010327 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Software Load Request – Message fie | Data element & segment validation | Negative | needs_client_input | p.414 | 1 |  | [TD-TC-010327.json](data_element_validation/test_data/TD-TC-010327.json) |
| TC-010328 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Software Load Request – Message fie | Data element & segment validation | Negative | needs_client_input | p.414 | 1 |  | [TD-TC-010328.json](data_element_validation/test_data/TD-TC-010328.json) |
| TC-010329 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Software Load Request – Message fie | Data element & segment validation | Negative | needs_client_input | p.384 | 1 |  | [TD-TC-010329.json](data_element_validation/test_data/TD-TC-010329.json) |
| TC-010330 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Software Load Request – Message fie | Data element & segment validation | Boundary | needs_client_input | p.384 | 1 |  | [TD-TC-010330.json](data_element_validation/test_data/TD-TC-010330.json) |
| TC-010331 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Software Load Request – Message fie | Data element & segment validation | Negative | needs_client_input | p.384 | 1 |  | [TD-TC-010331.json](data_element_validation/test_data/TD-TC-010331.json) |
| TC-010332 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Software Load Request – Message fie | Data element & segment validation | Negative | needs_client_input | p.384 | 1 |  | [TD-TC-010332.json](data_element_validation/test_data/TD-TC-010332.json) |
| TC-010333 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Software Load Request – Message fie | Data element & segment validation | Negative | needs_client_input | p.384 | 1 |  | [TD-TC-010333.json](data_element_validation/test_data/TD-TC-010333.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Software Load Request – Message structure @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-010534 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Software Load Request – Message str | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010534.json](data_element_validation/test_data/TD-TC-010534.json) |
| TC-010535 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Software Load Request – Message str | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010535.json](data_element_validation/test_data/TD-TC-010535.json) |
| TC-010536 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Software Load Request – Message str | Data element & segment validation | Negative | needs_client_input | p.414 | 1 |  | [TD-TC-010536.json](data_element_validation/test_data/TD-TC-010536.json) |
| TC-010537 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Software Load Request – Message str | Data element & segment validation | Negative | needs_client_input | p.384 | 1 |  | [TD-TC-010537.json](data_element_validation/test_data/TD-TC-010537.json) |
| TC-010538 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Software Load Request – Message str | Data element & segment validation | Positive | needs_client_input | p.; p. | 1 |  | [TD-TC-010538.json](data_element_validation/test_data/TD-TC-010538.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Table Load Request – Message fields @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-010334 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Table Load Request – Message fields | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010334.json](data_element_validation/test_data/TD-TC-010334.json) |
| TC-010335 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Table Load Request – Message fields | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010335.json](data_element_validation/test_data/TD-TC-010335.json) |
| TC-010336 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Table Load Request – Message fields | Data element & segment validation | Boundary | needs_client_input | p.417 | 1 |  | [TD-TC-010336.json](data_element_validation/test_data/TD-TC-010336.json) |
| TC-010337 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Table Load Request – Message fields | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010337.json](data_element_validation/test_data/TD-TC-010337.json) |
| TC-010338 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Table Load Request – Message fields | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010338.json](data_element_validation/test_data/TD-TC-010338.json) |
| TC-010339 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Table Load Request – Message fields | Data element & segment validation | Negative | needs_client_input | p.388 | 1 |  | [TD-TC-010339.json](data_element_validation/test_data/TD-TC-010339.json) |
| TC-010340 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Table Load Request – Message fields | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010340.json](data_element_validation/test_data/TD-TC-010340.json) |
| TC-010341 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Table Load Request – Message fields | Data element & segment validation | Boundary | needs_client_input | p.386 | 1 |  | [TD-TC-010341.json](data_element_validation/test_data/TD-TC-010341.json) |
| TC-010342 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Table Load Request – Message fields | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010342.json](data_element_validation/test_data/TD-TC-010342.json) |
| TC-010343 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Table Load Request – Message fields | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010343.json](data_element_validation/test_data/TD-TC-010343.json) |
| TC-010344 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Table Load Request – Message fields | Data element & segment validation | Negative | needs_client_input | p.414 | 1 |  | [TD-TC-010344.json](data_element_validation/test_data/TD-TC-010344.json) |
| TC-010345 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Table Load Request – Message fields | Data element & segment validation | Boundary | needs_client_input | p.414 | 1 |  | [TD-TC-010345.json](data_element_validation/test_data/TD-TC-010345.json) |
| TC-010346 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Table Load Request – Message fields | Data element & segment validation | Negative | needs_client_input | p.414 | 1 |  | [TD-TC-010346.json](data_element_validation/test_data/TD-TC-010346.json) |
| TC-010347 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Table Load Request – Message fields | Data element & segment validation | Negative | needs_client_input | p.414 | 1 |  | [TD-TC-010347.json](data_element_validation/test_data/TD-TC-010347.json) |
| TC-010348 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Table Load Request – Message fields | Data element & segment validation | Negative | needs_client_input | p.414 | 1 |  | [TD-TC-010348.json](data_element_validation/test_data/TD-TC-010348.json) |
| TC-010349 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Table Load Request – Message fields | Data element & segment validation | Negative | needs_client_input | p.384 | 1 |  | [TD-TC-010349.json](data_element_validation/test_data/TD-TC-010349.json) |
| TC-010350 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Table Load Request – Message fields | Data element & segment validation | Boundary | needs_client_input | p.384 | 1 |  | [TD-TC-010350.json](data_element_validation/test_data/TD-TC-010350.json) |
| TC-010351 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Table Load Request – Message fields | Data element & segment validation | Negative | needs_client_input | p.384 | 1 |  | [TD-TC-010351.json](data_element_validation/test_data/TD-TC-010351.json) |
| TC-010352 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Table Load Request – Message fields | Data element & segment validation | Negative | needs_client_input | p.384 | 1 |  | [TD-TC-010352.json](data_element_validation/test_data/TD-TC-010352.json) |
| TC-010353 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Table Load Request – Message fields | Data element & segment validation | Negative | needs_client_input | p.384 | 1 |  | [TD-TC-010353.json](data_element_validation/test_data/TD-TC-010353.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Table Load Request – Message structure @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-010522 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Table Load Request – Message struct | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010522.json](data_element_validation/test_data/TD-TC-010522.json) |
| TC-010523 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Table Load Request – Message struct | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010523.json](data_element_validation/test_data/TD-TC-010523.json) |
| TC-010524 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Table Load Request – Message struct | Data element & segment validation | Negative | needs_client_input | p.414 | 1 |  | [TD-TC-010524.json](data_element_validation/test_data/TD-TC-010524.json) |
| TC-010525 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Table Load Request – Message struct | Data element & segment validation | Negative | needs_client_input | p.384 | 1 |  | [TD-TC-010525.json](data_element_validation/test_data/TD-TC-010525.json) |
| TC-010526 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Table Load Request – Message struct | Data element & segment validation | Positive | needs_client_input | p.; p. | 1 |  | [TD-TC-010526.json](data_element_validation/test_data/TD-TC-010526.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Totals Request – Message structure @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-010449 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Totals Request – Message structure: | Data element & segment validation | Positive | needs_client_input | p. | 1 |  | [TD-TC-010449.json](data_element_validation/test_data/TD-TC-010449.json) |
| TC-010450 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Totals Request – Message structure: | Data element & segment validation | Positive | needs_client_input | p. | 1 |  | [TD-TC-010450.json](data_element_validation/test_data/TD-TC-010450.json) |
| TC-010451 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Totals Request – Message structure: | Data element & segment validation | Negative | ready | BR-ATL105-TRANSARMOR-66-5 p.66 | 1 |  | [TD-TC-010451.json](data_element_validation/test_data/TD-TC-010451.json) |
| TC-010452 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Totals Request – Message structure: | Data element & segment validation | Negative | needs_client_input | BR-179-3 p.179; BR-235-2 p.235 | 1 |  | [TD-TC-010452.json](data_element_validation/test_data/TD-TC-010452.json) |
| TC-010453 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Totals Request – Message structure: | Data element & segment validation | Negative | needs_client_input | p.[219, 395] | 1 |  | [TD-TC-010453.json](data_element_validation/test_data/TD-TC-010453.json) |
| TC-010454 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Totals Request – Message structure: | Data element & segment validation | Negative | needs_client_input | BR-179-3 p.179; BR-235-2 p.235 | 1 |  | [TD-TC-010454.json](data_element_validation/test_data/TD-TC-010454.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation Totals with Proprietary Data Load Request – Message structure @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-010488 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Totals with Proprietary Data Load R | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010488.json](data_element_validation/test_data/TD-TC-010488.json) |
| TC-010489 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Totals with Proprietary Data Load R | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010489.json](data_element_validation/test_data/TD-TC-010489.json) |
| TC-010490 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Totals with Proprietary Data Load R | Data element & segment validation | Negative | needs_client_input | p.419 | 1 |  | [TD-TC-010490.json](data_element_validation/test_data/TD-TC-010490.json) |
| TC-010491 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Totals with Proprietary Data Load R | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010491.json](data_element_validation/test_data/TD-TC-010491.json) |
| TC-010492 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Totals with Proprietary Data Load R | Data element & segment validation | Negative | needs_client_input | p.414 | 1 |  | [TD-TC-010492.json](data_element_validation/test_data/TD-TC-010492.json) |
| TC-010493 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Totals with Proprietary Data Load R | Data element & segment validation | Negative | needs_client_input | p.384 | 1 |  | [TD-TC-010493.json](data_element_validation/test_data/TD-TC-010493.json) |
| TC-010494 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Totals with Proprietary Data Load R | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-010494.json](data_element_validation/test_data/TD-TC-010494.json) |
| TC-010495 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Totals with Proprietary Data Load R | Data element & segment validation | Negative | needs_client_input | p.472 | 1 |  | [TD-TC-010495.json](data_element_validation/test_data/TD-TC-010495.json) |
| TC-010496 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Totals with Proprietary Data Load R | Data element & segment validation | Negative | needs_client_input | p.473 | 1 |  | [TD-TC-010496.json](data_element_validation/test_data/TD-TC-010496.json) |
| TC-010497 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Totals with Proprietary Data Load R | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010497.json](data_element_validation/test_data/TD-TC-010497.json) |
| TC-010498 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Totals with Proprietary Data Load R | Data element & segment validation | Negative | needs_client_input | p.372 | 1 |  | [TD-TC-010498.json](data_element_validation/test_data/TD-TC-010498.json) |
| TC-010499 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Totals with Proprietary Data Load R | Data element & segment validation | Negative | needs_client_input | p.375 | 1 |  | [TD-TC-010499.json](data_element_validation/test_data/TD-TC-010499.json) |
| TC-010500 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Totals with Proprietary Data Load R | Data element & segment validation | Negative | needs_client_input | p.374 | 1 |  | [TD-TC-010500.json](data_element_validation/test_data/TD-TC-010500.json) |
| TC-010501 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Totals with Proprietary Data Load R | Data element & segment validation | Positive | needs_client_input | p. | 1 |  | [TD-TC-010501.json](data_element_validation/test_data/TD-TC-010501.json) |
| TC-010502 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Totals with Proprietary Data Load R | Data element & segment validation | Positive | needs_client_input | p. | 1 |  | [TD-TC-010502.json](data_element_validation/test_data/TD-TC-010502.json) |
| TC-010503 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Totals with Proprietary Data Load R | Data element & segment validation | Negative | ready | BR-180-3 p.180; BR-263-2 p.263; BR-34-8 p.34 | 1 |  | [TD-TC-010503.json](data_element_validation/test_data/TD-TC-010503.json) |
| TC-010504 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Totals with Proprietary Data Load R | Data element & segment validation | Negative | needs_client_input | BR-180-3 p.180; BR-263-2 p.263 | 1 |  | [TD-TC-010504.json](data_element_validation/test_data/TD-TC-010504.json) |
| TC-010505 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Totals with Proprietary Data Load R | Data element & segment validation | Negative | needs_client_input | p.[219, 395] | 1 |  | [TD-TC-010505.json](data_element_validation/test_data/TD-TC-010505.json) |
| TC-010506 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS Totals with Proprietary Data Load R | Data element & segment validation | Negative | needs_client_input | BR-180-3 p.180; BR-263-2 p.263 | 1 |  | [TD-TC-010506.json](data_element_validation/test_data/TD-TC-010506.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Data Element Validation TransArmor Key Load Request – Message structure @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-010461 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS TransArmor Key Load Request – Messa | Data element & segment validation | Negative | needs_client_input | p.409 | 1 |  | [TD-TC-010461.json](data_element_validation/test_data/TD-TC-010461.json) |
| TC-010462 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS TransArmor Key Load Request – Messa | Data element & segment validation | Negative | ready | p.417 | 1 |  | [TD-TC-010462.json](data_element_validation/test_data/TD-TC-010462.json) |
| TC-010463 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS TransArmor Key Load Request – Messa | Data element & segment validation | Negative | needs_client_input | p.386 | 1 |  | [TD-TC-010463.json](data_element_validation/test_data/TD-TC-010463.json) |
| TC-010464 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS TransArmor Key Load Request – Messa | Data element & segment validation | Negative | needs_client_input | p.414 | 1 |  | [TD-TC-010464.json](data_element_validation/test_data/TD-TC-010464.json) |
| TC-010465 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS TransArmor Key Load Request – Messa | Data element & segment validation | Negative | needs_client_input | p.384 | 1 |  | [TD-TC-010465.json](data_element_validation/test_data/TD-TC-010465.json) |
| TC-010466 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS TransArmor Key Load Request – Messa | Data element & segment validation | Positive | needs_client_input | p. | 1 |  | [TD-TC-010466.json](data_element_validation/test_data/TD-TC-010466.json) |
| TC-010467 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS TransArmor Key Load Request – Messa | Data element & segment validation | Positive | needs_client_input | p. | 1 |  | [TD-TC-010467.json](data_element_validation/test_data/TD-TC-010467.json) |
| TC-010468 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS TransArmor Key Load Request – Messa | Data element & segment validation | Negative | ready | BR-ATL105-TRANSARMOR-41-1 p.41; BR-ATL105-TRANSARMOR-41-2 p.41; BR-ATL105-TRANSARMOR-66-1 p.66 | 1 |  | [TD-TC-010468.json](data_element_validation/test_data/TD-TC-010468.json) |
| TC-010469 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS TransArmor Key Load Request – Messa | Data element & segment validation | Negative | needs_client_input | BR-ATL105-TRANSARMOR-41-1 p.41 | 1 |  | [TD-TC-010469.json](data_element_validation/test_data/TD-TC-010469.json) |
| TC-010470 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS TransArmor Key Load Request – Messa | Data element & segment validation | Negative | needs_client_input | p.[395] | 1 |  | [TD-TC-010470.json](data_element_validation/test_data/TD-TC-010470.json) |
| TC-010471 BUYPASS ATL105 Data Element Validation MERCHANT 01 POS TransArmor Key Load Request – Messa | Data element & segment validation | Negative | needs_client_input | BR-ATL105-TRANSARMOR-41-1 p.41 | 1 |  | [TD-TC-010471.json](data_element_validation/test_data/TD-TC-010471.json) |

## BUYPASS ATL105 Terminal & Host Operations (`BR-A0098BFB`)

Supporting citations: p.77; p.522

### SC-ATL105-074DD2CC - BUYPASS ATL105 Terminal & Host Operations CA Public Key File Load Request @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-010749 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS CA Public Key File Load Request: | Terminal & host operation | Positive | needs_client_input | p.274; p.404; p.511 | 1 | OP_CA_PUBLIC_KEY_LOAD | [TD-TC-010749.json](terminal_and_host_operations/test_data/TD-TC-010749.json) |
| TC-010750 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS CA Public Key File Load Request: | Terminal & host operation | Negative | needs_client_input | p.274; p.404; p.404 | 1 | OP_CA_PUBLIC_KEY_LOAD | [TD-TC-010750.json](terminal_and_host_operations/test_data/TD-TC-010750.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Terminal & Host Operations Communications Test (Transaction Type 900) @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-010751 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Communications Test (Transaction | Terminal & host operation | Positive | ready | p.187; p.59; p.404 | 1 | OP_COMMUNICATIONS_TEST | [TD-TC-010751.json](terminal_and_host_operations/test_data/TD-TC-010751.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-010546 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Sto | Device-only | Negative | requires_review | p.520; p.335; p.335 | 1 |  | - |
| TC-010547 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Ret | Device-only | Negative | ready | p.520; p.511; p.83 | 1 |  | - |
| TC-010548 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Voi | Device-only | Negative | ready | p.520; p.511; p.83 | 1 |  | - |
| TC-010549 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Sof | Soft constraint | Positive | requires_review | BR-FISERV-EMV-GUIDE-115-10 p.115; BR-FISERV-EMV-GUIDE-115-13 p.115; BR-FISERV-EMV-GUIDE-115-16 p.115 | 1 |  | - |
| TC-010550 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Pre | Device-only | Negative | ready | p.520; p.511; p.83 | 1 |  | - |
| TC-010551 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Sof | Soft constraint | Positive | requires_review | BR-FISERV-EMV-GUIDE-120-11 p.120; BR-FISERV-EMV-GUIDE-120-3 p.120; p.511 | 1 |  | - |
| TC-010552 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Sof | Soft constraint | Positive | requires_review | BR-313-1 p.313; BR-313-2 p.313; p.511 | 1 |  | - |
| TC-010553 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Sof | Soft constraint | Positive | requires_review | BR-639-6 p.639; BR-639-7 p.639; p.511 | 1 |  | - |
| TC-010554 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Sof | Soft constraint | Positive | requires_review | BR-FISERV-EMV-GUIDE-195-2 p.195; p.511; p.83 | 1 |  | - |
| TC-010555 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Sof | Soft constraint | Positive | requires_review | BR-712-2 p.712; p.511; p.83 | 1 |  | - |
| TC-010556 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Sof | Soft constraint | Positive | requires_review | BR-49-4 p.49; p.511; p.83 | 1 |  | - |
| TC-010557 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Sof | Soft constraint | Positive | requires_review | BR-330-4 p.330; p.511; p.83 | 1 |  | - |
| TC-010558 BUYPASS ATL105 Terminal & Host Operations SAMPLE Petroleum POS Device & terminal behaviour | Soft constraint | Positive | requires_review | BR-BUYPASS-PIPS-18-4 p.18; p.511; p.83 | 1 |  | - |
| TC-010559 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Sof | Soft constraint | Positive | requires_review | BR-616-6 p.616; p.511; p.83 | 1 |  | - |
| TC-010560 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Bef | Terminal & host operation | Negative | ready | p.189; p.189; p.511 | 1 |  | - |
| TC-010561 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Loc | Terminal & host operation | Positive | ready | p.71; p.72; p.66 | 1 |  | - |
| TC-010562 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Run | Running total / state | Positive | requires_review | BR-199-2 p.199; p.511; p.83 | 1 |  | - |
| TC-010563 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Run | Running total / state | Positive | requires_review | BR-404-11 p.404; p.511; p.83 | 1 |  | - |
| TC-010564 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Run | Running total / state | Positive | requires_review | BR-404-7 p.404; p.511; p.83 | 1 |  | - |
| TC-010565 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Run | Running total / state | Positive | requires_review | BR-72-2 p.72; p.511; p.83 | 1 |  | - |
| TC-010566 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Ord | Ordering | Positive | requires_review | BR-ATL105-TRANSARMOR-67-1 p.67; p.511; p.83 | 1 |  | - |
| TC-010567 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Ord | Ordering | Positive | requires_review | BR-718-3 p.718; p.511; p.83 | 1 |  | - |
| TC-010568 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Ord | Ordering | Positive | requires_review | BR-47-7 p.47; p.511; p.83 | 1 |  | - |
| TC-010569 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Co- | Co-requirement / mutual exclusion | Negative | requires_review | BR-588-1 p.588; p.511; p.83 | 1 |  | - |
| TC-010570 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Rou | Routing | Negative | requires_review | BR-49-5 p.49; p.511; p.83 | 1 |  | - |
| TC-010571 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Rou | Routing | Negative | requires_review | BR-FISERV-EMV-GUIDE-87-8 p.87; p.511; p.83 | 1 |  | - |
| TC-010572 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Rou | Routing | Negative | requires_review | BR-577-3 p.577; p.511; p.83 | 1 |  | - |
| TC-010573 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Rou | Routing | Negative | requires_review | BR-FISERV-EMV-GUIDE-54-6 p.54; p.511; p.83 | 1 |  | - |
| TC-010574 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Rou | Routing | Negative | requires_review | BR-FISERV-EMV-GUIDE-74-4 p.74; p.511; p.83 | 1 |  | - |
| TC-010575 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Rou | Routing | Negative | requires_review | BR-FISERV-EMV-GUIDE-43-7 p.43; p.511; p.83 | 1 |  | - |
| TC-010576 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Rou | Routing | Negative | requires_review | BR-FISERV-EMV-GUIDE-88-14 p.88; p.511; p.83 | 1 |  | - |
| TC-010577 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Rou | Routing | Negative | requires_review | BR-FISERV-EMV-GUIDE-74-6 p.74; p.511; p.83 | 1 |  | - |
| TC-010578 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Rou | Routing | Negative | requires_review | BR-656-3 p.656; p.511; p.83 | 1 |  | - |
| TC-010579 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Rou | Routing | Negative | requires_review | BR-ATL105-TRANSARMOR-14-2 p.14; p.511; p.83 | 1 |  | - |
| TC-010580 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Rou | Routing | Negative | requires_review | BR-FISERV-EMV-GUIDE-125-1 p.125; p.511; p.83 | 1 |  | - |
| TC-010581 BUYPASS ATL105 Terminal & Host Operations SAMPLE Petroleum POS Device & terminal behaviour | Device checkpoint | Positive | requires_review | BR-BUYPASS-PIPS-21-2 p.21; p.511; p.83 | 1 |  | - |
| TC-010582 BUYPASS ATL105 Terminal & Host Operations SAMPLE Petroleum CAT Device & terminal behaviour | Device checkpoint | Positive | requires_review | BR-63-2 p.63; p.511; p.83 | 1 |  | - |
| TC-010583 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-FISERV-EMV-GUIDE-96-1 p.96; p.511; p.83 | 1 |  | - |
| TC-010584 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-FISERV-EMV-GUIDE-95-2 p.95; p.511; p.83 | 1 |  | - |
| TC-010585 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-475-4 p.475; BR-475-5 p.475; BR-475-6 p.475 | 1 |  | - |
| TC-010586 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-FISERV-EMV-GUIDE-101-6 p.101; BR-FISERV-EMV-GUIDE-101-7 p.101; BR-FISERV-EMV-GUIDE-101-8 p.101 | 1 |  | - |
| TC-010587 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-BUYPASS-DCT-18-4 p.18; BR-BUYPASS-DCT-25-1 p.25; BR-BUYPASS-DCT-25-2 p.25 | 1 |  | - |
| TC-010588 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-343-1 p.343; BR-343-2 p.343; BR-343-3 p.343 | 1 |  | - |
| TC-010589 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-364-4 p.364; BR-374-3 p.374; BR-374-4 p.374 | 1 |  | - |
| TC-010590 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-401-8 p.401; BR-401-9 p.401; BR-407-18 p.407 | 1 |  | - |
| TC-010591 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-469-1 p.469; BR-469-2 p.469; BR-469-4 p.469 | 1 |  | - |
| TC-010592 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-FISERV-EMV-GUIDE-98-4 p.98; BR-FISERV-EMV-GUIDE-98-5 p.98; BR-FISERV-EMV-GUIDE-100-1 p.100 | 1 |  | - |
| TC-010593 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-139-3 p.139; BR-139-6 p.139; p.511 | 1 |  | - |
| TC-010594 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-171-1 p.171; BR-172-2 p.172; p.511 | 1 |  | - |
| TC-010595 BUYPASS ATL105 Terminal & Host Operations SAMPLE Petroleum POS Device & terminal behaviour | Device checkpoint | Positive | requires_review | BR-BUYPASS-PIPS-24-6 p.24; BR-BUYPASS-PIPS-24-7 p.24; p.511 | 1 |  | - |
| TC-010596 BUYPASS ATL105 Terminal & Host Operations SAMPLE Petroleum POS Device & terminal behaviour | Device checkpoint | Positive | requires_review | BR-BUYPASS-PIPS-34-2 p.34; BR-BUYPASS-PIPS-34-6 p.34; p.511 | 1 |  | - |
| TC-010597 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-ATL105-TRANSARMOR-77-2 p.77; BR-ATL105-TRANSARMOR-77-3 p.77; p.511 | 1 |  | - |
| TC-010598 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-266-1 p.266; BR-266-2 p.266; BR-266-3 p.266 | 1 |  | - |
| TC-010599 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-34-1 p.34; BR-34-2 p.34; BR-34-4 p.34 | 1 |  | - |
| TC-010600 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-FISERV-EMV-GUIDE-37-2 p.37; BR-FISERV-EMV-GUIDE-37-8 p.37; BR-FISERV-EMV-GUIDE-39-5 p.39 | 1 |  | - |
| TC-010601 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-518-5 p.518; BR-518-6 p.518; BR-522-1 p.522 | 1 |  | - |
| TC-010602 BUYPASS ATL105 Terminal & Host Operations SAMPLE Petroleum CAT Device & terminal behaviour | Device checkpoint | Positive | requires_review | BR-61-5 p.61; BR-62-10 p.62; BR-63-7 p.63 | 1 |  | - |
| TC-010603 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-71-1 p.71; BR-76-1 p.76; BR-76-3 p.76 | 1 |  | - |
| TC-010604 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-FISERV-EMV-GUIDE-48-5 p.48; BR-FISERV-EMV-GUIDE-50-4 p.50; BR-FISERV-EMV-GUIDE-50-6 p.50 | 1 |  | - |
| TC-010605 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-66-1 p.66; BR-66-2 p.66; BR-66-3 p.66 | 1 |  | - |
| TC-010606 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-81-10 p.81; BR-85-11 p.85; BR-90-1 p.90 | 1 |  | - |
| TC-010607 BUYPASS ATL105 Terminal & Host Operations SAMPLE Petroleum POS Device & terminal behaviour | Device checkpoint | Positive | requires_review | BR-BUYPASS-PIPS-131-10 p.131; BR-BUYPASS-PIPS-131-11 p.131; BR-BUYPASS-PIPS-131-12 p.131 | 1 |  | - |
| TC-010608 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-FISERV-EMV-GUIDE-161-12 p.161; BR-FISERV-EMV-GUIDE-161-13 p.161; BR-FISERV-EMV-GUIDE-161-14 p.161 | 1 |  | - |
| TC-010609 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-252-1 p.252; BR-252-2 p.252; BR-252-3 p.252 | 1 |  | - |
| TC-010610 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-BUYPASS-DCT-41-1 p.41; BR-BUYPASS-DCT-41-2 p.41; BR-BUYPASS-DCT-41-3 p.41 | 1 |  | - |
| TC-010611 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-FISERV-EMV-GUIDE-76-3 p.76; BR-FISERV-EMV-GUIDE-76-4 p.76; BR-FISERV-EMV-GUIDE-77-4 p.77 | 1 |  | - |
| TC-010612 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-FISERV-EMV-GUIDE-104-2 p.104; BR-FISERV-EMV-GUIDE-105-1 p.105; BR-FISERV-EMV-GUIDE-105-7 p.105 | 1 |  | - |
| TC-010613 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-254-6 p.254; BR-257-3 p.257; BR-258-1 p.258 | 1 |  | - |
| TC-010614 BUYPASS ATL105 Terminal & Host Operations SAMPLE Petroleum CAT Device & terminal behaviour | Device checkpoint | Positive | requires_review | BR-BUYPASS-PIPS-27-11 p.27; p.511; p.83 | 1 |  | - |
| TC-010615 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-217-3 p.217; p.511; p.83 | 1 |  | - |
| TC-010616 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-BUYPASS-DCT-44-8 p.44; p.511; p.83 | 1 |  | - |
| TC-010617 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-545-6 p.545; p.511; p.83 | 1 |  | - |
| TC-010618 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-506-4 p.506; p.511; p.83 | 1 |  | - |
| TC-010619 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-138-1 p.138; p.511; p.83 | 1 |  | - |
| TC-010620 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-BUYPASS-DCT-8-3 p.8; p.511; p.83 | 1 |  | - |
| TC-010621 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-658-1 p.658; p.511; p.83 | 1 |  | - |
| TC-010622 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-ATL105-TRANSARMOR-32-2 p.32; p.511; p.83 | 1 |  | - |
| TC-010623 BUYPASS ATL105 Terminal & Host Operations SAMPLE Petroleum POS Device & terminal behaviour | Device checkpoint | Positive | requires_review | BR-BUYPASS-PIPS-140-6 p.140; p.511; p.83 | 1 |  | - |
| TC-010624 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-47-8 p.47; p.511; p.83 | 1 |  | - |
| TC-010625 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-210-3 p.210; p.511; p.83 | 1 |  | - |
| TC-010626 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-ATL105-TRANSARMOR-23-3 p.23; p.511; p.83 | 1 |  | - |
| TC-010627 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-ATL105-TRANSARMOR-27-1 p.27; p.511; p.83 | 1 |  | - |
| TC-010628 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-59-2 p.59; p.511; p.83 | 1 |  | - |
| TC-010629 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-157-5 p.157; p.511; p.83 | 1 |  | - |
| TC-010630 BUYPASS ATL105 Terminal & Host Operations SAMPLE Petroleum POS Device & terminal behaviour | Device checkpoint | Positive | requires_review | BR-BUYPASS-PIPS-174-2 p.174; p.511; p.83 | 1 |  | - |
| TC-010631 BUYPASS ATL105 Terminal & Host Operations SAMPLE Petroleum POS Device & terminal behaviour | Device checkpoint | Positive | requires_review | BR-BUYPASS-PIPS-23-6 p.23; p.511; p.83 | 1 |  | - |
| TC-010632 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-577-5 p.577; p.511; p.83 | 1 |  | - |
| TC-010633 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-ATL105-TRANSARMOR-46-6 p.46; p.511; p.83 | 1 |  | - |
| TC-010634 BUYPASS ATL105 Terminal & Host Operations SAMPLE Petroleum POS Device & terminal behaviour | Device checkpoint | Positive | requires_review | BR-BUYPASS-PIPS-17-2 p.17; p.511; p.83 | 1 |  | - |
| TC-010635 BUYPASS ATL105 Terminal & Host Operations SAMPLE Petroleum CAT Device & terminal behaviour | Device checkpoint | Positive | requires_review | BR-61-2 p.61; p.511; p.83 | 1 |  | - |
| TC-010636 BUYPASS ATL105 Terminal & Host Operations SAMPLE Petroleum POS Device & terminal behaviour | Device checkpoint | Positive | requires_review | BR-BUYPASS-PIPS-18-9 p.18; p.511; p.83 | 1 |  | - |
| TC-010637 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-FISERV-EMV-GUIDE-130-1 p.130; BR-FISERV-EMV-GUIDE-130-2 p.130; BR-FISERV-EMV-GUIDE-135-1 p.135 | 1 |  | - |
| TC-010638 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-43-4 p.43; BR-44-2 p.44; BR-45-2 p.45 | 1 |  | - |
| TC-010639 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-FISERV-EMV-GUIDE-56-7 p.56; BR-FISERV-EMV-GUIDE-56-8 p.56; BR-FISERV-EMV-GUIDE-56-9 p.56 | 1 |  | - |
| TC-010640 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-FISERV-EMV-GUIDE-94-1 p.94; BR-FISERV-EMV-GUIDE-95-1 p.95; BR-FISERV-EMV-GUIDE-96-3 p.96 | 1 |  | - |
| TC-010641 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-FISERV-EMV-GUIDE-110-1 p.110; BR-FISERV-EMV-GUIDE-111-1 p.111; BR-FISERV-EMV-GUIDE-111-2 p.111 | 1 |  | - |
| TC-010642 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-FISERV-EMV-GUIDE-151-2 p.151; BR-FISERV-EMV-GUIDE-151-3 p.151; BR-FISERV-EMV-GUIDE-152-10 p.152 | 1 |  | - |
| TC-010643 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-FISERV-EMV-GUIDE-161-10 p.161; BR-FISERV-EMV-GUIDE-161-11 p.161; BR-FISERV-EMV-GUIDE-161-15 p.161 | 1 |  | - |
| TC-010644 BUYPASS ATL105 Terminal & Host Operations SAMPLE Petroleum POS Device & terminal behaviour | Device checkpoint | Positive | requires_review | BR-BUYPASS-PIPS-173-1 p.173; BR-BUYPASS-PIPS-175-2 p.175; BR-BUYPASS-PIPS-175-3 p.175 | 1 |  | - |
| TC-010645 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-FISERV-EMV-GUIDE-183-2 p.183; BR-FISERV-EMV-GUIDE-183-3 p.183; BR-FISERV-EMV-GUIDE-183-7 p.183 | 1 |  | - |
| TC-010646 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-FISERV-EMV-GUIDE-26-1 p.26; BR-FISERV-EMV-GUIDE-26-2 p.26; BR-FISERV-EMV-GUIDE-26-3 p.26 | 1 |  | - |
| TC-010647 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-364-3 p.364; BR-368-7 p.368; BR-370-2 p.370 | 1 |  | - |
| TC-010648 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-39-1 p.39; BR-39-2 p.39; BR-40-1 p.40 | 1 |  | - |
| TC-010649 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-FISERV-EMV-GUIDE-42-1 p.42; BR-FISERV-EMV-GUIDE-42-2 p.42; BR-FISERV-EMV-GUIDE-42-3 p.42 | 1 |  | - |
| TC-010650 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-FISERV-EMV-GUIDE-46-4 p.46; BR-FISERV-EMV-GUIDE-48-2 p.48; BR-FISERV-EMV-GUIDE-49-2 p.49 | 1 |  | - |
| TC-010651 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-FISERV-EMV-GUIDE-51-6 p.51; BR-FISERV-EMV-GUIDE-51-8 p.51; BR-FISERV-EMV-GUIDE-52-1 p.52 | 1 |  | - |
| TC-010652 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-FISERV-EMV-GUIDE-63-6 p.63; BR-FISERV-EMV-GUIDE-63-7 p.63; BR-FISERV-EMV-GUIDE-63-8 p.63 | 1 |  | - |
| TC-010653 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-FISERV-EMV-GUIDE-67-5 p.67; BR-FISERV-EMV-GUIDE-67-7 p.67; BR-FISERV-EMV-GUIDE-68-10 p.68 | 1 |  | - |
| TC-010654 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-FISERV-EMV-GUIDE-70-8 p.70; BR-FISERV-EMV-GUIDE-70-9 p.70; BR-FISERV-EMV-GUIDE-71-1 p.71 | 1 |  | - |
| TC-010655 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-FISERV-EMV-GUIDE-72-5 p.72; BR-FISERV-EMV-GUIDE-72-6 p.72; BR-FISERV-EMV-GUIDE-72-7 p.72 | 1 |  | - |
| TC-010656 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-FISERV-EMV-GUIDE-75-5 p.75; BR-FISERV-EMV-GUIDE-76-11 p.76; BR-FISERV-EMV-GUIDE-77-3 p.77 | 1 |  | - |
| TC-010657 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-81-11 p.81; BR-81-12 p.81; BR-81-2 p.81 | 1 |  | - |
| TC-010658 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-91-13 p.91; BR-91-3 p.91; BR-91-5 p.91 | 1 |  | - |
| TC-010659 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-BUYPASS-DCT-11-1 p.11; BR-BUYPASS-DCT-11-2 p.11; p.511 | 1 |  | - |
| TC-010660 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-ATL105-TRANSARMOR-13-5 p.13; BR-ATL105-TRANSARMOR-13-7 p.13; p.511 | 1 |  | - |
| TC-010661 BUYPASS ATL105 Terminal & Host Operations SAMPLE Petroleum POS Device & terminal behaviour | Device checkpoint | Positive | requires_review | BR-BUYPASS-PIPS-131-3 p.131; BR-BUYPASS-PIPS-131-4 p.131; p.511 | 1 |  | - |
| TC-010662 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-138-10 p.138; BR-138-9 p.138; p.511 | 1 |  | - |
| TC-010663 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-139-1 p.139; BR-139-4 p.139; p.511 | 1 |  | - |
| TC-010664 BUYPASS ATL105 Terminal & Host Operations SAMPLE Petroleum POS Device & terminal behaviour | Device checkpoint | Positive | requires_review | BR-FISERV-EMV-GUIDE-178-3 p.178; BR-FISERV-EMV-GUIDE-178-4 p.178; p.511 | 1 |  | - |
| TC-010665 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-184-1 p.184; BR-185-1 p.185; p.511 | 1 |  | - |
| TC-010666 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-FISERV-EMV-GUIDE-199-6 p.199; BR-FISERV-EMV-GUIDE-199-7 p.199; p.511 | 1 |  | - |
| TC-010667 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-ATL105-TRANSARMOR-27-2 p.27; BR-ATL105-TRANSARMOR-28-4 p.28; p.511 | 1 |  | - |
| TC-010668 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-ATL105-TRANSARMOR-33-2 p.33; BR-ATL105-TRANSARMOR-33-4 p.33; p.511 | 1 |  | - |
| TC-010669 BUYPASS ATL105 Terminal & Host Operations SAMPLE Petroleum POS Device & terminal behaviour | Device checkpoint | Positive | requires_review | BR-BUYPASS-PIPS-33-1 p.33; BR-BUYPASS-PIPS-33-4 p.33; p.511 | 1 |  | - |
| TC-010670 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-503-1 p.503; BR-504-1 p.504; p.511 | 1 |  | - |
| TC-010671 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-569-1 p.569; BR-632-1 p.632; p.511 | 1 |  | - |
| TC-010672 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-701-2 p.701; BR-701-3 p.701; p.511 | 1 |  | - |
| TC-010673 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-BUYPASS-IIN-9-4 p.9; BR-BUYPASS-IIN-10-1 p.10; p.511 | 1 |  | - |
| TC-010674 BUYPASS ATL105 Terminal & Host Operations SAMPLE Petroleum POS Device & terminal behaviour | Device checkpoint | Positive | requires_review | BR-BUYPASS-PIPS-135-2 p.135; BR-BUYPASS-PIPS-135-3 p.135; BR-BUYPASS-PIPS-136-1 p.136 | 1 |  | - |
| TC-010675 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-160-10 p.160; BR-160-9 p.160; BR-162-5 p.162 | 1 |  | - |
| TC-010676 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-ATL105-TRANSARMOR-40-5 p.40; BR-ATL105-TRANSARMOR-40-6 p.40; BR-ATL105-TRANSARMOR-40-7 p.40 | 1 |  | - |
| TC-010677 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-48-3 p.48; BR-48-6 p.48; BR-48-7 p.48 | 1 |  | - |
| TC-010678 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-BUYPASS-DCT-18-2 p.18; BR-BUYPASS-DCT-21-2 p.21; BR-BUYPASS-DCT-21-3 p.21 | 1 |  | - |
| TC-010679 BUYPASS ATL105 Terminal & Host Operations SAMPLE Petroleum POS Device & terminal behaviour | Device checkpoint | Positive | requires_review | BR-BUYPASS-PIPS-35-2 p.35; BR-BUYPASS-PIPS-35-3 p.35; BR-BUYPASS-PIPS-35-4 p.35 | 1 |  | - |
| TC-010680 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-519-1 p.519; BR-520-2 p.520; BR-521-1 p.521 | 1 |  | - |
| TC-010681 BUYPASS ATL105 Terminal & Host Operations SAMPLE Hospitality POS Device & terminal behavio | Device checkpoint | Positive | requires_review | BR-64-2 p.64; BR-64-4 p.64; BR-64-5 p.64 | 1 |  | - |
| TC-010682 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-72-3 p.72; BR-72-4 p.72; BR-72-6 p.72 | 1 |  | - |
| TC-010683 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-FISERV-EMV-GUIDE-141-3 p.141; BR-FISERV-EMV-GUIDE-141-4 p.141; BR-FISERV-EMV-GUIDE-142-2 p.142 | 1 |  | - |
| TC-010684 BUYPASS ATL105 Terminal & Host Operations SAMPLE Petroleum POS Device & terminal behaviour | Device checkpoint | Positive | requires_review | BR-FISERV-EMV-GUIDE-169-3 p.169; BR-FISERV-EMV-GUIDE-169-6 p.169; BR-FISERV-EMV-GUIDE-173-2 p.173 | 1 |  | - |
| TC-010685 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-189-1 p.189; BR-189-2 p.189; BR-189-3 p.189 | 1 |  | - |
| TC-010686 BUYPASS ATL105 Terminal & Host Operations SAMPLE Petroleum CAT Device & terminal behaviour | Device checkpoint | Positive | requires_review | BR-BUYPASS-PIPS-27-10 p.27; BR-BUYPASS-PIPS-27-3 p.27; BR-BUYPASS-PIPS-27-4 p.27 | 1 |  | - |
| TC-010687 BUYPASS ATL105 Terminal & Host Operations SAMPLE Petroleum POS Device & terminal behaviour | Device checkpoint | Positive | requires_review | BR-BUYPASS-PIPS-16-10 p.16; BR-BUYPASS-PIPS-16-11 p.16; BR-BUYPASS-PIPS-16-5 p.16 | 1 |  | - |
| TC-010688 BUYPASS ATL105 Terminal & Host Operations SAMPLE Petroleum CAT Device & terminal behaviour | Device checkpoint | Positive | requires_review | BR-61-1 p.61; BR-61-4 p.61; BR-62-1 p.62 | 1 |  | - |
| TC-010689 BUYPASS ATL105 Terminal & Host Operations SAMPLE Petroleum POS Device & terminal behaviour | Device checkpoint | Positive | requires_review | BR-BUYPASS-PIPS-183-1 p.183; BR-BUYPASS-PIPS-183-2 p.183; BR-BUYPASS-PIPS-183-3 p.183 | 1 |  | - |
| TC-010690 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-FISERV-EMV-GUIDE-163-14 p.163; BR-FISERV-EMV-GUIDE-163-15 p.163; BR-FISERV-EMV-GUIDE-163-3 p.163 | 1 |  | - |
| TC-010691 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-ATL105-TRANSARMOR-46-1 p.46; BR-ATL105-TRANSARMOR-57-10 p.57; BR-ATL105-TRANSARMOR-57-4 p.57 | 1 |  | - |
| TC-010692 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-92-9 p.92; BR-93-1 p.93; BR-93-2 p.93 | 1 |  | - |
| TC-010693 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-FISERV-EMV-GUIDE-156-3 p.156; BR-FISERV-EMV-GUIDE-156-4 p.156; BR-FISERV-EMV-GUIDE-156-8 p.156 | 1 |  | - |
| TC-010694 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-ATL105-TRANSARMOR-19-1 p.19; p.511; p.83 | 1 |  | - |
| TC-010695 BUYPASS ATL105 Terminal & Host Operations SAMPLE Petroleum POS Device & terminal behaviour | Device checkpoint | Positive | requires_review | BR-BUYPASS-PIPS-140-3 p.140; p.511; p.83 | 1 |  | - |
| TC-010696 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-547-1 p.547; p.511; p.83 | 1 |  | - |
| TC-010697 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-FISERV-EMV-GUIDE-116-9 p.116; p.511; p.83 | 1 |  | - |
| TC-010698 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-53-5 p.53; p.511; p.83 | 1 |  | - |
| TC-010699 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-ATL105-TRANSARMOR-20-2 p.20; p.511; p.83 | 1 |  | - |
| TC-010700 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-56-8 p.56; p.511; p.83 | 1 |  | - |
| TC-010701 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-154-3 p.154; p.511; p.83 | 1 |  | - |
| TC-010702 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-469-3 p.469; p.511; p.83 | 1 |  | - |
| TC-010703 BUYPASS ATL105 Terminal & Host Operations SAMPLE Petroleum POS Device & terminal behaviour | Device checkpoint | Positive | requires_review | BR-BUYPASS-PIPS-17-1 p.17; p.511; p.83 | 1 |  | - |
| TC-010704 BUYPASS ATL105 Terminal & Host Operations SAMPLE Petroleum CAT Device & terminal behaviour | Device checkpoint | Positive | requires_review | BR-BUYPASS-PIPS-28-6 p.28; p.511; p.83 | 1 |  | - |
| TC-010705 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-BUYPASS-PIPS-29-7 p.29; p.511; p.83 | 1 |  | - |
| TC-010706 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-66-4 p.66; p.511; p.83 | 1 |  | - |
| TC-010707 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-188-3 p.188; p.511; p.83 | 1 |  | - |
| TC-010708 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-FISERV-EMV-GUIDE-37-9 p.37; p.511; p.83 | 1 |  | - |
| TC-010709 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-ATL105-TRANSARMOR-12-2 p.12; p.511; p.83 | 1 |  | - |
| TC-010710 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-718-6 p.718; p.511; p.83 | 1 |  | - |
| TC-010711 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-BUYPASS-MTAP-44-2 p.44; p.511; p.83 | 1 |  | - |
| TC-010712 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-ATL105-TRANSARMOR-26-1 p.26; p.511; p.83 | 1 |  | - |
| TC-010713 BUYPASS ATL105 Terminal & Host Operations SAMPLE Hospitality POS Device & terminal behavio | Device checkpoint | Positive | requires_review | BR-730-4 p.730; p.511; p.83 | 1 |  | - |
| TC-010714 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-ATL105-TRANSARMOR-35-9 p.35; p.511; p.83 | 1 |  | - |
| TC-010715 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Device & terminal behaviour: Dev | Device checkpoint | Positive | requires_review | BR-ATL105-TRANSARMOR-16-6 p.16; p.511; p.83 | 1 |  | - |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Terminal & Host Operations Downloads (Downline Load Request) @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-010752 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Downloads (Downline Load Request | Terminal & host operation | Positive | needs_client_input | p.190; p.189; p.511 | 1 | OP_TABLE_LOAD | [TD-TC-010752.json](terminal_and_host_operations/test_data/TD-TC-010752.json) |
| TC-010753 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Downloads (Downline Load Request | Terminal & host operation | Positive | needs_client_input | p.193; p.189; p.511 | 1 | OP_PHONE_LOAD | [TD-TC-010753.json](terminal_and_host_operations/test_data/TD-TC-010753.json) |
| TC-010754 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Downloads (Downline Load Request | Terminal & host operation | Positive | needs_client_input | p.195; p.189; p.511 | 1 | OP_DATE_TIME_LOAD | [TD-TC-010754.json](terminal_and_host_operations/test_data/TD-TC-010754.json) |
| TC-010755 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Downloads (Downline Load Request | Terminal & host operation | Positive | needs_client_input | p.197; p.189; p.511 | 1 | OP_SOFTWARE_LOAD | [TD-TC-010755.json](terminal_and_host_operations/test_data/TD-TC-010755.json) |
| TC-010756 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Downloads (Downline Load Request | Terminal & host operation | Positive | needs_client_input | p.202; p.189; p.511 | 1 | OP_MONERIS_KEY_LOAD | [TD-TC-010756.json](terminal_and_host_operations/test_data/TD-TC-010756.json) |
| TC-010757 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Downloads (Downline Load Request | Terminal & host operation | Negative | needs_client_input | p.190; p.511; p.83 | 1 | OP_TABLE_LOAD | [TD-TC-010757.json](terminal_and_host_operations/test_data/TD-TC-010757.json) |
| TC-010758 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Downloads (Downline Load Request | Terminal & host operation | Positive | needs_client_input | p.189; p.189; p.511 | 1 | Purchase/Capture | [TD-TC-010758.step1.purchase.json](terminal_and_host_operations/test_data/TD-TC-010758.step1.purchase.json) |
|  |  |  |  |  | 2 | OP_TABLE_LOAD | [TD-TC-010758.step2.table-load.json](terminal_and_host_operations/test_data/TD-TC-010758.step2.table-load.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Terminal & Host Operations Electronic Mail Request @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-010729 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Electronic Mail Request: Retriev | Terminal & host operation | Positive | needs_client_input | p.522; p.511; p.83 | 1 | OP_EMAIL_RETRIEVE | [TD-TC-010729.json](terminal_and_host_operations/test_data/TD-TC-010729.json) |
| TC-010730 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Electronic Mail Request: Retriev | Terminal & host operation | Positive | needs_client_input | p.522; p.511; p.83 | 1 | OP_EMAIL_PROPRIETARY | [TD-TC-010730.json](terminal_and_host_operations/test_data/TD-TC-010730.json) |
| TC-010731 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Electronic Mail Request: Reset t | Terminal & host operation | Positive | needs_client_input | p.522; p.511; p.83 | 1 | OP_EMAIL_RESET | [TD-TC-010731.json](terminal_and_host_operations/test_data/TD-TC-010731.json) |
| TC-010732 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Electronic Mail Request: Submit  | Terminal & host operation | Positive | needs_client_input | p.522; p.511; p.83 | 1 | OP_EMAIL_SUBMIT | [TD-TC-010732.json](terminal_and_host_operations/test_data/TD-TC-010732.json) |
| TC-010733 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Electronic Mail Request: Retriev | Terminal & host operation | Negative | needs_client_input | p.522; p.404; p.511 | 1 | OP_EMAIL_RETRIEVE | [TD-TC-010733.json](terminal_and_host_operations/test_data/TD-TC-010733.json) |
| TC-010734 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Electronic Mail Request: Retriev | Terminal & host operation | Negative | needs_client_input | p.522; p.404; p.511 | 1 | OP_EMAIL_PROPRIETARY | [TD-TC-010734.json](terminal_and_host_operations/test_data/TD-TC-010734.json) |
| TC-010735 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Electronic Mail Request: Reset t | Terminal & host operation | Negative | needs_client_input | p.522; p.404; p.511 | 1 | OP_EMAIL_RESET | [TD-TC-010735.json](terminal_and_host_operations/test_data/TD-TC-010735.json) |
| TC-010736 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Electronic Mail Request: Submit  | Terminal & host operation | Negative | needs_client_input | p.522; p.404; p.511 | 1 | OP_EMAIL_SUBMIT | [TD-TC-010736.json](terminal_and_host_operations/test_data/TD-TC-010736.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Terminal & Host Operations Proprietary Data Load Request @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-010737 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Proprietary Data Load Request: R | Terminal & host operation | Positive | needs_client_input | p.522; p.257; p.511 | 1 | OP_DATA_RECEIPT_TEXT | [TD-TC-010737.json](terminal_and_host_operations/test_data/TD-TC-010737.json) |
| TC-010738 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Proprietary Data Load Request: R | Terminal & host operation | Positive | needs_client_input | p.522; p.258; p.511 | 1 | OP_DATA_CARD_TABLE | [TD-TC-010738.json](terminal_and_host_operations/test_data/TD-TC-010738.json) |
| TC-010739 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Proprietary Data Load Request: S | Terminal & host operation | Positive | needs_client_input | p.522; p.258; p.511 | 1 | OP_DATA_SITE_CONFIG | [TD-TC-010739.json](terminal_and_host_operations/test_data/TD-TC-010739.json) |
| TC-010740 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Proprietary Data Load Request: R | Terminal & host operation | Positive | needs_client_input | p.260; p.511; p.83 | 1 | OP_DATA_HOST_DISCOUNT | [TD-TC-010740.json](terminal_and_host_operations/test_data/TD-TC-010740.json) |
| TC-010741 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Proprietary Data Load Request: S | Terminal & host operation | Positive | needs_client_input | p.522; p.262; p.511 | 1 | OP_DATA_FUEL_VOLUME | [TD-TC-010741.json](terminal_and_host_operations/test_data/TD-TC-010741.json) |
| TC-010742 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Proprietary Data Load Request: R | Terminal & host operation | Negative | needs_client_input | p.522; p.257; p.404 | 1 | OP_DATA_RECEIPT_TEXT | [TD-TC-010742.json](terminal_and_host_operations/test_data/TD-TC-010742.json) |
| TC-010743 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Proprietary Data Load Request: R | Terminal & host operation | Negative | needs_client_input | p.522; p.258; p.404 | 1 | OP_DATA_CARD_TABLE | [TD-TC-010743.json](terminal_and_host_operations/test_data/TD-TC-010743.json) |
| TC-010744 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Proprietary Data Load Request: S | Terminal & host operation | Negative | needs_client_input | p.522; p.258; p.404 | 1 | OP_DATA_SITE_CONFIG | [TD-TC-010744.json](terminal_and_host_operations/test_data/TD-TC-010744.json) |
| TC-010745 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Proprietary Data Load Request: R | Terminal & host operation | Negative | needs_client_input | p.260; p.404; p.511 | 1 | OP_DATA_HOST_DISCOUNT | [TD-TC-010745.json](terminal_and_host_operations/test_data/TD-TC-010745.json) |
| TC-010746 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Proprietary Data Load Request: S | Terminal & host operation | Negative | needs_client_input | p.522; p.262; p.404 | 1 | OP_DATA_FUEL_VOLUME | [TD-TC-010746.json](terminal_and_host_operations/test_data/TD-TC-010746.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Terminal & Host Operations Totals Request (Prompt Code 990) @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-010716 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Totals Request: Totals for the c | Terminal & host operation | Positive | needs_client_input | p.419; p.522; p.237 | 1 | OP_TOTALS | [TD-TC-010716.json](terminal_and_host_operations/test_data/TD-TC-010716.json) |
| TC-010717 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Totals Request: Totals for the m | Terminal & host operation | Positive | needs_client_input | p.419; p.522; p.237 | 1 | OP_TOTALS | [TD-TC-010717.json](terminal_and_host_operations/test_data/TD-TC-010717.json) |
| TC-010718 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Totals Request: Totals for the s | Terminal & host operation | Positive | needs_client_input | p.419; p.522; p.237 | 1 | OP_TOTALS | [TD-TC-010718.json](terminal_and_host_operations/test_data/TD-TC-010718.json) |
| TC-010719 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Totals Request: Totals for the t | Terminal & host operation | Positive | needs_client_input | p.419; p.522; p.237 | 1 | OP_TOTALS | [TD-TC-010719.json](terminal_and_host_operations/test_data/TD-TC-010719.json) |
| TC-010720 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Totals Request: Totals since the | Terminal & host operation | Positive | needs_client_input | p.419; p.522; p.237 | 1 | OP_TOTALS | [TD-TC-010720.json](terminal_and_host_operations/test_data/TD-TC-010720.json) |
| TC-010721 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Totals Request: Clear all totals | Terminal & host operation | Positive | needs_client_input | p.419; p.522; p.237 | 1 | OP_TOTALS | [TD-TC-010721.json](terminal_and_host_operations/test_data/TD-TC-010721.json) |
| TC-010722 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Totals Request: Totals for a spe | Terminal & host operation | Positive | blocked_verification | p.522; p.237; p.419 | 1 | OP_TOTALS | [TD-TC-010722.step1.totals.json](terminal_and_host_operations/test_data/TD-TC-010722.step1.totals.json) |
|  |  |  |  |  | 2 | OP_TOTALS | [TD-TC-010722.step2.totals.json](terminal_and_host_operations/test_data/TD-TC-010722.step2.totals.json) |
| TC-010723 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Totals Request: Totals for a dat | Terminal & host operation | Negative | needs_client_input | p.419; p.511; p.83 | 1 | OP_TOTALS | [TD-TC-010723.json](terminal_and_host_operations/test_data/TD-TC-010723.json) |
| TC-010724 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Totals Request: Totals with an e | Terminal & host operation | Negative | needs_client_input | p.77; p.511; p.83 | 1 | OP_TOTALS | [TD-TC-010724.json](terminal_and_host_operations/test_data/TD-TC-010724.json) |
| TC-010725 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Totals Request: Totals for the c | Terminal & host operation | Negative | needs_client_input | p.419; p.522; p.237 | 1 | OP_TOTALS | [TD-TC-010725.json](terminal_and_host_operations/test_data/TD-TC-010725.json) |
| TC-010726 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Totals Request: Totals for a spe | Terminal & host operation | Negative | blocked_verification | p.522; p.237; p.419 | 1 | OP_TOTALS | [TD-TC-010726.step1.totals.json](terminal_and_host_operations/test_data/TD-TC-010726.step1.totals.json) |
|  |  |  |  |  | 2 | OP_TOTALS | [TD-TC-010726.step2.totals.json](terminal_and_host_operations/test_data/TD-TC-010726.step2.totals.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Terminal & Host Operations Totals with Proprietary Data Load Request (Prompt Code 990) @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-010727 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Totals with Proprietary Data Loa | Terminal & host operation | Positive | needs_client_input | p.263; p.263; p.511 | 1 | OP_TOTALS_PROPRIETARY | [TD-TC-010727.json](terminal_and_host_operations/test_data/TD-TC-010727.json) |
| TC-010728 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Totals with Proprietary Data Loa | Terminal & host operation | Negative | needs_client_input | p.263; p.263; p.404 | 1 | OP_TOTALS_PROPRIETARY | [TD-TC-010728.json](terminal_and_host_operations/test_data/TD-TC-010728.json) |

### SC-ATL105-074DD2CC - BUYPASS ATL105 Terminal & Host Operations TransArmor Key Load Request @ General
- Status: valid; context status: None

| Test case | Technique | Polarity | Status | Rules (pages) | Step | Message | Test data file |
|---|---|---|---|---|---:|---|---|
| TC-010747 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS TransArmor Key Load Request: Tra | Terminal & host operation | Positive | needs_client_input | p.253; p.404; p.511 | 1 | OP_TRANSARMOR_KEY_LOAD | [TD-TC-010747.json](terminal_and_host_operations/test_data/TD-TC-010747.json) |
| TC-010748 BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS TransArmor Key Load Request: Tra | Terminal & host operation | Negative | needs_client_input | p.253; p.404; p.404 | 1 | OP_TRANSARMOR_KEY_LOAD | [TD-TC-010748.json](terminal_and_host_operations/test_data/TD-TC-010748.json) |

## Reverse index - context -> scenarios

| Context | Scenarios |
|---|---:|
| Credential on File · customer present; card not present | 4 |
| General | 52 |
| General Retail · attended POS | 28 |
| General Retail · unattended CAT (awaiting SME) | 10 |
| Hospitality · attended POS | 14 |
| Hospitality · unattended CAT (awaiting SME) | 10 |
| Mail Order · mail and/or telephone order | 4 |
| Merchant category 5542 (Automated Fuel Dispensers) · unattended CAT | 5 |
| Merchant category 6051 (cryptocurrency purchase) · attended POS | 7 |
| Merchant category 6211 (high risk security) · attended POS | 7 |
| Petroleum · attended POS | 21 |
| Petroleum · unattended CAT (fuel machine) | 10 |
| Supermarket · attended POS (awaiting SME) | 28 |
| Supermarket · unattended CAT (awaiting SME) | 10 |
| Utilities · attended POS (awaiting SME) | 28 |
| Utilities · unattended CAT (awaiting SME) | 10 |

## Reverse index - rule -> test cases

| Rule (page) | Test cases | Examples |
|---|---:|---|
| BR-112-2 p.112 | 6 | TC-010363, TC-010365, TC-010367, TC-010412, TC-010413 |
| BR-138-1 p.138 | 1 | TC-010619 |
| BR-138-10 p.138 | 1 | TC-010662 |
| BR-138-9 p.138 | 1 | TC-010662 |
| BR-139-1 p.139 | 1 | TC-010663 |
| BR-139-3 p.139 | 1 | TC-010593 |
| BR-139-4 p.139 | 1 | TC-010663 |
| BR-139-6 p.139 | 1 | TC-010593 |
| BR-145-2 p.145 | 1 | TC-009729 |
| BR-146-2 p.146 | 2 | TC-009730, TC-009731 |
| BR-147-1 p.147 | 2 | TC-009730, TC-009731 |
| BR-148-1 p.148 | 1 | TC-009729 |
| BR-149-1 p.149 | 2 | TC-009730, TC-009731 |
| BR-152-1 p.152 | 2 | TC-009729, TC-009730 |
| BR-153-1 p.153 | 8 | TC-008854, TC-008897, TC-008940, TC-008980, TC-009019 |
| BR-154-2 p.154 | 2 | TC-009730, TC-009731 |
| BR-154-3 p.154 | 1 | TC-010701 |
| BR-156-4 p.156 | 2 | TC-009730, TC-009731 |
| BR-157-5 p.157 | 1 | TC-010629 |
| BR-160-10 p.160 | 1 | TC-010675 |
| BR-160-9 p.160 | 1 | TC-010675 |
| BR-162-2 p.162 | 1 | TC-009719 |
| BR-162-5 p.162 | 1 | TC-010675 |
| BR-171-1 p.171 | 1 | TC-010594 |
| BR-172-2 p.172 | 1 | TC-010594 |
| BR-179-3 p.179 | 2 | TC-010452, TC-010454 |
| BR-179-5 p.179 | 1 | TC-010484 |
| BR-180-3 p.180 | 6 | TC-010484, TC-010485, TC-010487, TC-010503, TC-010504 |
| BR-181-1 p.181 | 74 | TC-008884, TC-008885, TC-008928, TC-008929, TC-008971 |
| BR-183-1 p.183 | 74 | TC-008884, TC-008885, TC-008928, TC-008929, TC-008971 |
| BR-184-1 p.184 | 1 | TC-010665 |
| BR-185-1 p.185 | 1 | TC-010665 |
| BR-185-2 p.185 | 2 | TC-010458, TC-010460 |
| BR-188-3 p.188 | 1 | TC-010707 |
| BR-189-1 p.189 | 1 | TC-010685 |
| BR-189-2 p.189 | 1 | TC-010685 |
| BR-189-3 p.189 | 1 | TC-010685 |
| BR-189-4 p.189 | 1 | TC-010685 |
| BR-190-4 p.190 | 3 | TC-010516, TC-010517, TC-010519 |
| BR-193-1 p.193 | 3 | TC-010516, TC-010517, TC-010519 |
| BR-193-4 p.193 | 1 | TC-010516 |
| BR-195-2 p.195 | 1 | TC-010516 |
| BR-199-2 p.199 | 1 | TC-010562 |
| BR-200-1 p.200 | 1 | TC-010685 |
| BR-200-4 p.200 | 1 | TC-010484 |
| BR-206-7 p.206 | 1 | TC-010364 |
| BR-209-3 p.209 | 1 | TC-008887 |
| BR-210-3 p.210 | 1 | TC-010625 |
| BR-217-3 p.217 | 1 | TC-010615 |
| BR-235-2 p.235 | 2 | TC-010452, TC-010454 |
| BR-235-7 p.235 | 74 | TC-008884, TC-008885, TC-008928, TC-008929, TC-008971 |
| BR-240-1 p.240 | 17 | TC-008894, TC-008936, TC-008978, TC-009018, TC-009057 |
| BR-240-3 p.240 | 2 | TC-010458, TC-010460 |
| BR-252-1 p.252 | 1 | TC-010609 |
| BR-252-2 p.252 | 1 | TC-010609 |
| BR-252-3 p.252 | 18 | TC-008894, TC-008936, TC-008978, TC-009018, TC-009057 |
| BR-252-4 p.252 | 1 | TC-010609 |
| BR-252-6 p.252 | 1 | TC-010609 |
| BR-254-6 p.254 | 1 | TC-010613 |
| BR-257-3 p.257 | 1 | TC-010613 |
| BR-258-1 p.258 | 1 | TC-010613 |
| BR-259-1 p.259 | 1 | TC-010613 |
| BR-260-1 p.260 | 1 | TC-010613 |
| BR-260-2 p.260 | 1 | TC-010613 |
| BR-262-1 p.262 | 1 | TC-010613 |
| BR-263-2 p.263 | 3 | TC-010503, TC-010504, TC-010506 |
| BR-266-1 p.266 | 1 | TC-010598 |
| BR-266-2 p.266 | 1 | TC-010598 |
| BR-266-3 p.266 | 18 | TC-008894, TC-008936, TC-008978, TC-009018, TC-009057 |
| BR-313-1 p.313 | 1 | TC-010552 |
| BR-313-2 p.313 | 1 | TC-010552 |
| BR-315-4 p.315 | 9 | TC-009399, TC-009400, TC-009401, TC-009402, TC-009403 |
| BR-315-6 p.315 | 8 | TC-008890, TC-008932, TC-008974, TC-009014, TC-009053 |
| BR-317-5 p.317 | 8 | TC-008890, TC-008932, TC-008974, TC-009014, TC-009053 |
| BR-317-9 p.317 | 8 | TC-008890, TC-008932, TC-008974, TC-009014, TC-009053 |
| BR-330-4 p.330 | 1 | TC-010557 |
| BR-34-1 p.34 | 1 | TC-010599 |
| BR-34-2 p.34 | 1 | TC-010599 |
| BR-34-4 p.34 | 1 | TC-010599 |
| BR-34-8 p.34 | 1 | TC-010503 |
| BR-343-1 p.343 | 1 | TC-010588 |
| BR-343-2 p.343 | 1 | TC-010588 |
| BR-343-3 p.343 | 1 | TC-010588 |
| BR-344-1 p.344 | 1 | TC-010588 |
| BR-346-1 p.346 | 1 | TC-010588 |
| BR-346-2 p.346 | 1 | TC-010588 |
| BR-352-1 p.352 | 1 | TC-010588 |
| BR-352-2 p.352 | 1 | TC-010588 |
| BR-364-3 p.364 | 1 | TC-010647 |
| BR-364-4 p.364 | 1 | TC-010589 |
| BR-365-5 p.365 | 7 | TC-008871, TC-008914, TC-008957, TC-008997, TC-009036 |
| BR-368-1 p.368 | 28 | TC-008874, TC-008884, TC-008918, TC-008928, TC-008961 |
| BR-368-2 p.368 | 56 | TC-009214, TC-009215, TC-009216, TC-009226, TC-009229 |
| BR-368-7 p.368 | 51 | TC-008876, TC-008877, TC-008881, TC-008920, TC-008921 |
| BR-370-2 p.370 | 1 | TC-010647 |
| BR-370-6 p.370 | 1 | TC-010647 |
| BR-371-2 p.371 | 3 | TC-008960, TC-009000, TC-009019 |
| BR-372-1 p.372 | 7 | TC-008871, TC-008914, TC-008957, TC-008997, TC-009036 |
| BR-374-3 p.374 | 1 | TC-010589 |
| BR-374-4 p.374 | 1 | TC-010589 |
| BR-377-2 p.377 | 1 | TC-010589 |
| BR-379-1 p.379 | 1 | TC-010647 |
| BR-380-2 p.380 | 1 | TC-010647 |
| BR-380-3 p.380 | 1 | TC-010647 |
| BR-381-4 p.381 | 1 | TC-010647 |
| BR-39-1 p.39 | 31 | TC-008878, TC-008882, TC-008922, TC-008926, TC-008965 |
| BR-39-2 p.39 | 1 | TC-010648 |
| BR-391-7 p.391 | 12 | TC-009179, TC-009191, TC-009192, TC-009193, TC-009205 |
| BR-394-1 p.394 | 1 | TC-010589 |
| BR-394-2 p.394 | 1 | TC-010589 |
| BR-396-3 p.396 | 74 | TC-008884, TC-008885, TC-008928, TC-008929, TC-008971 |
| BR-40-1 p.40 | 1 | TC-010648 |
| BR-40-12 p.40 | 1 | TC-010648 |
| BR-40-13 p.40 | 48 | TC-008873, TC-008878, TC-008879, TC-008917, TC-008922 |
| BR-40-2 p.40 | 1 | TC-010648 |
| BR-40-3 p.40 | 1 | TC-010648 |
| BR-40-4 p.40 | 11 | TC-008873, TC-008917, TC-008959, TC-008999, TC-009038 |
| BR-40-6 p.40 | 1 | TC-010648 |
| BR-40-9 p.40 | 43 | TC-008869, TC-008875, TC-008912, TC-008919, TC-008955 |
| BR-400-4 p.400 | 1 | TC-010589 |
| BR-400-5 p.400 | 1 | TC-010589 |
| BR-401-8 p.401 | 1 | TC-010590 |
| BR-401-9 p.401 | 1 | TC-010590 |
| BR-403-2 p.403 | 74 | TC-008853, TC-008892, TC-008896, TC-008934, TC-008940 |
| BR-403-4 p.403 | 14 | TC-009179, TC-009187, TC-009191, TC-009192, TC-009193 |
| BR-404-10 p.404 | 8 | TC-009179, TC-009192, TC-009193, TC-009206, TC-009385 |
| BR-404-11 p.404 | 1 | TC-010563 |
| BR-404-3 p.404 | 58 | TC-009207, TC-009230, TC-009231, TC-009254, TC-009259 |
| BR-404-7 p.404 | 1 | TC-010564 |
| BR-404-8 p.404 | 8 | TC-009179, TC-009192, TC-009193, TC-009206, TC-009385 |
| BR-404-9 p.404 | 8 | TC-009179, TC-009192, TC-009193, TC-009206, TC-009385 |
| BR-407-18 p.407 | 1 | TC-010590 |
| BR-409-1 p.409 | 66 | TC-009211, TC-009214, TC-009215, TC-009216, TC-009226 |
| BR-409-2 p.409 | 48 | TC-008867, TC-008869, TC-008910, TC-008912, TC-008953 |
| BR-415-7 p.415 | 1 | TC-010590 |
| BR-416-1 p.416 | 1 | TC-010590 |
| BR-416-2 p.416 | 1 | TC-010590 |
| BR-416-3 p.416 | 1 | TC-010590 |
| BR-416-4 p.416 | 1 | TC-010590 |
| BR-43-3 p.43 | 8 | TC-008880, TC-008924, TC-008967, TC-009007, TC-009046 |
| BR-43-4 p.43 | 1 | TC-010638 |
| BR-44-1 p.44 | 10 | TC-008873, TC-008917, TC-008959, TC-008999, TC-009038 |
| BR-44-2 p.44 | 1 | TC-010638 |
| BR-440-3 p.440 | 1 | TC-009718 |
| BR-45-2 p.45 | 1 | TC-010638 |
| BR-45-5 p.45 | 10 | TC-008873, TC-008917, TC-008959, TC-008999, TC-009038 |
| BR-45-7 p.45 | 1 | TC-010638 |
| BR-45-8 p.45 | 1 | TC-010638 |
| BR-469-1 p.469 | 1 | TC-010591 |
| BR-469-2 p.469 | 1 | TC-010591 |
| BR-469-3 p.469 | 4 | TC-010484, TC-010485, TC-010487, TC-010702 |
| BR-469-4 p.469 | 1 | TC-010591 |
| BR-469-5 p.469 | 1 | TC-010591 |
| BR-47-1 p.47 | 9 | TC-008883, TC-008927, TC-008970, TC-009010, TC-009049 |
| BR-47-3 p.47 | 1 | TC-010638 |
| BR-47-5 p.47 | 1 | TC-010638 |
| BR-47-7 p.47 | 1 | TC-010568 |
| BR-47-8 p.47 | 1 | TC-010624 |
| BR-470-1 p.470 | 1 | TC-010591 |
| BR-470-4 p.470 | 1 | TC-010591 |
| BR-471-1 p.471 | 1 | TC-010591 |
| BR-471-2 p.471 | 1 | TC-010591 |
| BR-475-4 p.475 | 1 | TC-010585 |
| BR-475-5 p.475 | 1 | TC-010585 |
| BR-475-6 p.475 | 1 | TC-010585 |
| BR-475-7 p.475 | 1 | TC-010585 |
| BR-476-1 p.476 | 1 | TC-010585 |
| BR-476-2 p.476 | 1 | TC-010585 |
| BR-476-3 p.476 | 1 | TC-010585 |
| BR-48-3 p.48 | 1 | TC-010677 |
| BR-48-6 p.48 | 1 | TC-010677 |
| BR-48-7 p.48 | 1 | TC-010677 |
| BR-481-3 p.481 | 1 | TC-010585 |
| BR-49-4 p.49 | 1 | TC-010556 |
| BR-49-5 p.49 | 1 | TC-010570 |
| BR-503-1 p.503 | 1 | TC-010670 |
| BR-504-1 p.504 | 1 | TC-010670 |
| BR-506-4 p.506 | 1 | TC-010618 |
| BR-518-5 p.518 | 1 | TC-010601 |
| BR-518-6 p.518 | 1 | TC-010601 |
| BR-519-1 p.519 | 1 | TC-010680 |
| BR-520-2 p.520 | 1 | TC-010680 |
| BR-521-1 p.521 | 1 | TC-010680 |
| BR-522-1 p.522 | 1 | TC-010601 |
| BR-522-2 p.522 | 1 | TC-010680 |
| BR-53-2 p.53 | 7 | TC-008871, TC-008914, TC-008957, TC-008997, TC-009036 |
| BR-53-5 p.53 | 1 | TC-010698 |
| BR-545-1 p.545 | 2 | TC-010363, TC-010412 |
| BR-545-2 p.545 | 2 | TC-010363, TC-010412 |
| BR-545-5 p.545 | 8 | TC-008893, TC-008935, TC-008977, TC-009017, TC-009056 |
| BR-545-6 p.545 | 1 | TC-010617 |
| BR-547-1 p.547 | 1 | TC-010696 |
| BR-555-3 p.555 | 8 | TC-008854, TC-008897, TC-008940, TC-008980, TC-009019 |
| BR-56-8 p.56 | 8 | TC-008871, TC-008914, TC-008957, TC-008997, TC-009036 |
| BR-561-1 p.561 | 1 | TC-009098 |
| BR-561-2 p.561 | 1 | TC-009098 |
| BR-569-1 p.569 | 9 | TC-008858, TC-008901, TC-008940, TC-008980, TC-009019 |
| BR-572-3 p.572 | 8 | TC-008855, TC-008898, TC-008942, TC-008982, TC-009021 |
| BR-575-1 p.575 | 2 | TC-010362, TC-010411 |
| BR-575-4 p.575 | 2 | TC-010362, TC-010411 |
| BR-575-5 p.575 | 2 | TC-010362, TC-010411 |
| BR-577-1 p.577 | 8 | TC-008864, TC-008907, TC-008940, TC-008980, TC-009019 |
| BR-577-2 p.577 | 8 | TC-008865, TC-008908, TC-008940, TC-008980, TC-009019 |
| BR-577-3 p.577 | 1 | TC-010572 |
| BR-577-5 p.577 | 1 | TC-010632 |
| BR-581-2 p.581 | 9 | TC-009399, TC-009400, TC-009401, TC-009402, TC-009403 |
| BR-583-1 p.583 | 4 | TC-008860, TC-008903, TC-009680, TC-009686 |
| BR-583-2 p.583 | 4 | TC-008860, TC-008903, TC-009680, TC-009686 |
| BR-583-3 p.583 | 12 | TC-008860, TC-008861, TC-008903, TC-008904, TC-008947 |
| BR-588-1 p.588 | 1 | TC-010569 |
| BR-59-2 p.59 | 1 | TC-010628 |
| BR-590-3 p.590 | 2 | TC-009117, TC-009118 |
| BR-594-4 p.594 | 2 | TC-009117, TC-009118 |
| BR-597-1 p.597 | 8 | TC-008866, TC-008909, TC-008940, TC-008980, TC-009019 |
| BR-607-3 p.607 | 8 | TC-008891, TC-008933, TC-008975, TC-009015, TC-009054 |
| BR-61-1 p.61 | 1 | TC-010688 |
| BR-61-2 p.61 | 1 | TC-010635 |
| BR-61-4 p.61 | 1 | TC-010688 |
| BR-61-5 p.61 | 1 | TC-010602 |
| BR-610-3 p.610 | 2 | TC-010362, TC-010411 |
| BR-614-4 p.614 | 8 | TC-008863, TC-008906, TC-008949, TC-008989, TC-009028 |
| BR-614-8 p.614 | 8 | TC-008863, TC-008906, TC-008949, TC-008989, TC-009028 |
| BR-616-6 p.616 | 1 | TC-010559 |
| BR-62-1 p.62 | 1 | TC-010688 |
| BR-62-10 p.62 | 1 | TC-010602 |
| BR-62-4 p.62 | 1 | TC-010688 |
| BR-62-6 p.62 | 1 | TC-010688 |
| BR-62-7 p.62 | 6 | TC-010363, TC-010365, TC-010367, TC-010412, TC-010413 |
| BR-622-1 p.622 | 9 | TC-009399, TC-009400, TC-009401, TC-009402, TC-009403 |
| BR-628-2 p.628 | 8 | TC-009208, TC-009232, TC-009260, TC-009281, TC-009302 |
| BR-63-2 p.63 | 1 | TC-010582 |
| BR-63-6 p.63 | 1 | TC-010688 |
| BR-63-7 p.63 | 1 | TC-010602 |
| BR-632-1 p.632 | 1 | TC-010671 |
| BR-639-2 p.639 | 1 | TC-009720 |
| BR-639-6 p.639 | 1 | TC-010553 |
| BR-639-7 p.639 | 1 | TC-010553 |
| BR-64-1 p.64 | 128 | TC-008853, TC-008892, TC-008896, TC-008934, TC-008940 |
| BR-64-2 p.64 | 1 | TC-010681 |
| BR-64-4 p.64 | 1 | TC-010681 |
| BR-64-5 p.64 | 1 | TC-010681 |
| BR-64-6 p.64 | 1 | TC-010681 |
| BR-656-3 p.656 | 1 | TC-010578 |
| BR-658-1 p.658 | 1 | TC-010621 |
| BR-66-1 p.66 | 1 | TC-010605 |
| BR-66-2 p.66 | 1 | TC-010605 |
| BR-66-3 p.66 | 1 | TC-010605 |
| BR-66-4 p.66 | 1 | TC-010706 |
| BR-66-5 p.66 | 1 | TC-010605 |
| BR-663-1 p.663 | 8 | TC-008893, TC-008935, TC-008977, TC-009017, TC-009056 |
| BR-663-2 p.663 | 8 | TC-008893, TC-008935, TC-008977, TC-009017, TC-009056 |
| BR-663-4 p.663 | 8 | TC-008893, TC-008935, TC-008977, TC-009017, TC-009056 |
| BR-664-4 p.664 | 8 | TC-008893, TC-008935, TC-008977, TC-009017, TC-009056 |
| BR-701-2 p.701 | 1 | TC-010672 |
| BR-701-3 p.701 | 1 | TC-010672 |
| BR-71-1 p.71 | 1 | TC-010603 |
| BR-712-2 p.712 | 1 | TC-010555 |
| BR-713-1 p.713 | 1 | TC-008979 |
| BR-713-9 p.713 | 1 | TC-009132 |
| BR-715-19 p.715 | 1 | TC-009729 |
| BR-718-3 p.718 | 1 | TC-010567 |
| BR-718-6 p.718 | 1 | TC-010710 |
| BR-72-1 p.72 | 1 | TC-010503 |
| BR-72-2 p.72 | 1 | TC-010565 |
| BR-72-3 p.72 | 1 | TC-010682 |
| BR-72-4 p.72 | 1 | TC-010682 |
| BR-72-6 p.72 | 1 | TC-010682 |
| BR-728-2 p.728 | 1 | TC-009108 |
| BR-730-4 p.730 | 1 | TC-010713 |
| BR-76-1 p.76 | 1 | TC-010603 |
| BR-76-2 p.76 | 1 | TC-010682 |
| BR-76-3 p.76 | 1 | TC-010603 |
| BR-81-10 p.81 | 1 | TC-010606 |
| BR-81-11 p.81 | 1 | TC-010657 |
| BR-81-12 p.81 | 1 | TC-010657 |
| BR-81-2 p.81 | 1 | TC-010657 |
| BR-81-3 p.81 | 4 | TC-008960, TC-009000, TC-009019, TC-010657 |
| BR-81-4 p.81 | 1 | TC-010657 |
| BR-81-5 p.81 | 1 | TC-010657 |
| BR-81-9 p.81 | 1 | TC-010657 |
| BR-83-1 p.83 | 18 | TC-009099, TC-009130, TC-009134, TC-009193, TC-009205 |
| BR-83-2 p.83 | 155 | TC-008853, TC-008885, TC-008886, TC-008892, TC-008896 |
| BR-84-3 p.84 | 50 | TC-008876, TC-008877, TC-008881, TC-008920, TC-008921 |
| BR-84-5 p.84 | 194 | TC-008853, TC-008876, TC-008877, TC-008881, TC-008885 |
| BR-84-6 p.84 | 47 | TC-008874, TC-008876, TC-008918, TC-008920, TC-008961 |
| BR-84-8 p.84 | 38 | TC-008873, TC-008875, TC-008881, TC-008917, TC-008919 |
| BR-84-9 p.84 | 62 | TC-008867, TC-008874, TC-008884, TC-008910, TC-008918 |
| BR-85-10 p.85 | 35 | TC-009209, TC-009213, TC-009225, TC-009233, TC-009237 |
| BR-85-11 p.85 | 1 | TC-010606 |
| BR-85-2 p.85 | 8 | TC-009224, TC-009248, TC-009274, TC-009295, TC-009316 |
| BR-85-3 p.85 | 2 | TC-009358, TC-009422 |
| BR-85-4 p.85 | 1 | TC-009098 |
| BR-85-9 p.85 | 25 | TC-009213, TC-009225, TC-009237, TC-009249, TC-009265 |
| BR-86-4 p.86 | 1 | TC-010657 |
| BR-87-3 p.87 | 50 | TC-008876, TC-008877, TC-008881, TC-008920, TC-008921 |
| BR-89-10 p.89 | 2 | TC-009717, TC-009718 |
| BR-89-3 p.89 | 2 | TC-009717, TC-009718 |
| BR-89-5 p.89 | 2 | TC-009717, TC-009718 |
| BR-90-1 p.90 | 1 | TC-010606 |
| BR-91-13 p.91 | 1 | TC-010658 |
| BR-91-3 p.91 | 1 | TC-010658 |
| BR-91-5 p.91 | 1 | TC-010658 |
| BR-91-6 p.91 | 1 | TC-010658 |
| BR-91-9 p.91 | 1 | TC-010658 |
| BR-92-10 p.92 | 1 | TC-010658 |
| BR-92-2 p.92 | 1 | TC-010658 |
| BR-92-4 p.92 | 1 | TC-010658 |
| BR-92-9 p.92 | 1 | TC-010692 |
| BR-93-1 p.93 | 1 | TC-010692 |
| BR-93-2 p.93 | 1 | TC-010692 |
| BR-93-3 p.93 | 1 | TC-010692 |
| BR-93-4 p.93 | 1 | TC-010692 |
| BR-94-2 p.94 | 1 | TC-010692 |
| BR-94-3 p.94 | 1 | TC-010606 |
| BR-94-5 p.94 | 8 | TC-008891, TC-008933, TC-008975, TC-009015, TC-009054 |
| BR-94-6 p.94 | 4 | TC-008960, TC-009000, TC-009019, TC-010692 |
| BR-95-3 p.95 | 4 | TC-008960, TC-009000, TC-009019, TC-010692 |
| BR-ATL105-TRANSARMOR-12-2 p.12 | 1 | TC-010709 |
| BR-ATL105-TRANSARMOR-13-5 p.13 | 1 | TC-010660 |
| BR-ATL105-TRANSARMOR-13-6 p.13 | 3 | TC-008960, TC-009000, TC-009019 |
| BR-ATL105-TRANSARMOR-13-7 p.13 | 1 | TC-010660 |
| BR-ATL105-TRANSARMOR-14-2 p.14 | 1 | TC-010579 |
| BR-ATL105-TRANSARMOR-16-6 p.16 | 1 | TC-010715 |
| BR-ATL105-TRANSARMOR-19-1 p.19 | 1 | TC-010694 |
| BR-ATL105-TRANSARMOR-20-2 p.20 | 1 | TC-010699 |
| BR-ATL105-TRANSARMOR-21-1 p.21 | 31 | TC-009428, TC-009434, TC-009436, TC-009437, TC-009443 |
| BR-ATL105-TRANSARMOR-23-3 p.23 | 1 | TC-010626 |
| BR-ATL105-TRANSARMOR-26-1 p.26 | 1 | TC-010712 |
| BR-ATL105-TRANSARMOR-27-1 p.27 | 1 | TC-010627 |
| BR-ATL105-TRANSARMOR-27-2 p.27 | 1 | TC-010667 |
| BR-ATL105-TRANSARMOR-28-4 p.28 | 1 | TC-010667 |
| BR-ATL105-TRANSARMOR-32-2 p.32 | 1 | TC-010622 |
| BR-ATL105-TRANSARMOR-33-2 p.33 | 1 | TC-010668 |
| BR-ATL105-TRANSARMOR-33-4 p.33 | 1 | TC-010668 |
| BR-ATL105-TRANSARMOR-35-9 p.35 | 1 | TC-010714 |
| BR-ATL105-TRANSARMOR-40-5 p.40 | 1 | TC-010676 |
| BR-ATL105-TRANSARMOR-40-6 p.40 | 1 | TC-010676 |
| BR-ATL105-TRANSARMOR-40-7 p.40 | 1 | TC-010676 |
| BR-ATL105-TRANSARMOR-41-1 p.41 | 3 | TC-010468, TC-010469, TC-010471 |
| BR-ATL105-TRANSARMOR-41-2 p.41 | 1 | TC-010468 |
| BR-ATL105-TRANSARMOR-46-1 p.46 | 1 | TC-010691 |
| BR-ATL105-TRANSARMOR-46-6 p.46 | 1 | TC-010633 |
| BR-ATL105-TRANSARMOR-52-3 p.52 | 8 | TC-008894, TC-008936, TC-008978, TC-009018, TC-009057 |
| BR-ATL105-TRANSARMOR-52-4 p.52 | 8 | TC-008894, TC-008936, TC-008978, TC-009018, TC-009057 |
| BR-ATL105-TRANSARMOR-57-10 p.57 | 1 | TC-010691 |
| BR-ATL105-TRANSARMOR-57-4 p.57 | 1 | TC-010691 |
| BR-ATL105-TRANSARMOR-57-6 p.57 | 3 | TC-008960, TC-009000, TC-009019 |
| BR-ATL105-TRANSARMOR-62-1 p.62 | 1 | TC-010691 |
| BR-ATL105-TRANSARMOR-62-2 p.62 | 1 | TC-010691 |
| BR-ATL105-TRANSARMOR-62-5 p.62 | 1 | TC-010691 |
| BR-ATL105-TRANSARMOR-62-7 p.62 | 1 | TC-010691 |
| BR-ATL105-TRANSARMOR-65-4 p.65 | 8 | TC-009179, TC-009192, TC-009193, TC-009206, TC-009385 |
| BR-ATL105-TRANSARMOR-66-1 p.66 | 1 | TC-010468 |
| BR-ATL105-TRANSARMOR-66-5 p.66 | 1 | TC-010451 |
| BR-ATL105-TRANSARMOR-67-1 p.67 | 2 | TC-010457, TC-010566 |
| BR-ATL105-TRANSARMOR-70-1 p.70 | 74 | TC-008853, TC-008892, TC-008896, TC-008934, TC-008940 |
| BR-ATL105-TRANSARMOR-70-3 p.70 | 4 | TC-009179, TC-009192, TC-009193, TC-009206 |
| BR-ATL105-TRANSARMOR-71-2 p.71 | 1 | TC-010691 |
| BR-ATL105-TRANSARMOR-76-5 p.76 | 6 | TC-009343, TC-009361, TC-009363, TC-009414, TC-009425 |
| BR-ATL105-TRANSARMOR-77-2 p.77 | 1 | TC-010597 |
| BR-ATL105-TRANSARMOR-77-3 p.77 | 1 | TC-010597 |
| BR-BUYPASS-DCT-11-1 p.11 | 1 | TC-010659 |
| BR-BUYPASS-DCT-11-2 p.11 | 1 | TC-010659 |
| BR-BUYPASS-DCT-18-2 p.18 | 1 | TC-010678 |
| BR-BUYPASS-DCT-18-4 p.18 | 1 | TC-010587 |
| BR-BUYPASS-DCT-21-2 p.21 | 1 | TC-010678 |
| BR-BUYPASS-DCT-21-3 p.21 | 1 | TC-010678 |
| BR-BUYPASS-DCT-21-4 p.21 | 1 | TC-010678 |
| BR-BUYPASS-DCT-25-1 p.25 | 1 | TC-010587 |
| BR-BUYPASS-DCT-25-2 p.25 | 1 | TC-010587 |
| BR-BUYPASS-DCT-28-2 p.28 | 1 | TC-010587 |
| BR-BUYPASS-DCT-30-1 p.30 | 1 | TC-010587 |
| BR-BUYPASS-DCT-30-2 p.30 | 1 | TC-010587 |
| BR-BUYPASS-DCT-39-1 p.39 | 1 | TC-010587 |
| BR-BUYPASS-DCT-39-2 p.39 | 1 | TC-010587 |
| BR-BUYPASS-DCT-41-1 p.41 | 1 | TC-010610 |
| BR-BUYPASS-DCT-41-2 p.41 | 1 | TC-010610 |
| BR-BUYPASS-DCT-41-3 p.41 | 1 | TC-010610 |
| BR-BUYPASS-DCT-43-1 p.43 | 1 | TC-010610 |
| BR-BUYPASS-DCT-43-3 p.43 | 1 | TC-010610 |
| BR-BUYPASS-DCT-44-8 p.44 | 1 | TC-010616 |
| BR-BUYPASS-DCT-8-3 p.8 | 1 | TC-010620 |
| BR-BUYPASS-IIN-10-1 p.10 | 1 | TC-010673 |
| BR-BUYPASS-IIN-9-4 p.9 | 1 | TC-010673 |
| BR-BUYPASS-MTAP-44-2 p.44 | 1 | TC-010711 |
| BR-BUYPASS-PIPS-130-3 p.130 | 2 | TC-009723, TC-009724 |
| BR-BUYPASS-PIPS-131-10 p.131 | 1 | TC-010607 |
| BR-BUYPASS-PIPS-131-11 p.131 | 1 | TC-010607 |
| BR-BUYPASS-PIPS-131-12 p.131 | 1 | TC-010607 |
| BR-BUYPASS-PIPS-131-3 p.131 | 1 | TC-010661 |
| BR-BUYPASS-PIPS-131-4 p.131 | 1 | TC-010661 |
| BR-BUYPASS-PIPS-131-6 p.131 | 1 | TC-010607 |
| BR-BUYPASS-PIPS-131-9 p.131 | 1 | TC-010607 |
| BR-BUYPASS-PIPS-135-2 p.135 | 1 | TC-010674 |
| BR-BUYPASS-PIPS-135-3 p.135 | 1 | TC-010674 |
| BR-BUYPASS-PIPS-136-1 p.136 | 1 | TC-010674 |
| BR-BUYPASS-PIPS-140-1 p.140 | 2 | TC-009723, TC-009724 |
| BR-BUYPASS-PIPS-140-3 p.140 | 1 | TC-010695 |
| BR-BUYPASS-PIPS-140-4 p.140 | 24 | TC-009573, TC-009574, TC-009575, TC-009576, TC-009577 |
| BR-BUYPASS-PIPS-140-6 p.140 | 1 | TC-010623 |
| BR-BUYPASS-PIPS-16-10 p.16 | 1 | TC-010687 |
| BR-BUYPASS-PIPS-16-11 p.16 | 1 | TC-010687 |
| BR-BUYPASS-PIPS-16-5 p.16 | 1 | TC-010687 |
| BR-BUYPASS-PIPS-16-6 p.16 | 1 | TC-010687 |
| BR-BUYPASS-PIPS-16-8 p.16 | 1 | TC-010687 |
| BR-BUYPASS-PIPS-16-9 p.16 | 1 | TC-010687 |
| BR-BUYPASS-PIPS-17-1 p.17 | 1 | TC-010703 |
| BR-BUYPASS-PIPS-17-2 p.17 | 1 | TC-010634 |
| BR-BUYPASS-PIPS-173-1 p.173 | 1 | TC-010644 |
| BR-BUYPASS-PIPS-174-2 p.174 | 1 | TC-010630 |
| BR-BUYPASS-PIPS-175-2 p.175 | 1 | TC-010644 |
| BR-BUYPASS-PIPS-175-3 p.175 | 1 | TC-010644 |
| BR-BUYPASS-PIPS-177-2 p.177 | 1 | TC-010644 |
| BR-BUYPASS-PIPS-177-3 p.177 | 1 | TC-010644 |
| BR-BUYPASS-PIPS-178-1 p.178 | 1 | TC-010644 |
| BR-BUYPASS-PIPS-178-2 p.178 | 1 | TC-010644 |
| BR-BUYPASS-PIPS-179-1 p.179 | 1 | TC-010644 |
| BR-BUYPASS-PIPS-18-4 p.18 | 1 | TC-010558 |
| BR-BUYPASS-PIPS-18-9 p.18 | 1 | TC-010636 |
| BR-BUYPASS-PIPS-183-1 p.183 | 1 | TC-010689 |
| BR-BUYPASS-PIPS-183-2 p.183 | 1 | TC-010689 |
| BR-BUYPASS-PIPS-183-3 p.183 | 1 | TC-010689 |
| BR-BUYPASS-PIPS-185-2 p.185 | 1 | TC-009726 |
| BR-BUYPASS-PIPS-185-5 p.185 | 1 | TC-010689 |
| BR-BUYPASS-PIPS-186-1 p.186 | 1 | TC-010689 |
| BR-BUYPASS-PIPS-188-2 p.188 | 1 | TC-010689 |
| BR-BUYPASS-PIPS-188-3 p.188 | 1 | TC-010689 |
| BR-BUYPASS-PIPS-21-2 p.21 | 1 | TC-010581 |
| BR-BUYPASS-PIPS-23-6 p.23 | 1 | TC-010631 |
| BR-BUYPASS-PIPS-24-2 p.24 | 24 | TC-009550, TC-009553, TC-009554, TC-009557, TC-009558 |
| BR-BUYPASS-PIPS-24-3 p.24 | 48 | TC-009550, TC-009553, TC-009554, TC-009557, TC-009558 |
| BR-BUYPASS-PIPS-24-6 p.24 | 1 | TC-010595 |
| BR-BUYPASS-PIPS-24-7 p.24 | 1 | TC-010595 |
| BR-BUYPASS-PIPS-25-1 p.25 | 1 | TC-009722 |
| BR-BUYPASS-PIPS-27-10 p.27 | 1 | TC-010686 |
| BR-BUYPASS-PIPS-27-11 p.27 | 1 | TC-010614 |
| BR-BUYPASS-PIPS-27-3 p.27 | 1 | TC-010686 |
| BR-BUYPASS-PIPS-27-4 p.27 | 1 | TC-010686 |
| BR-BUYPASS-PIPS-27-7 p.27 | 1 | TC-010686 |
| BR-BUYPASS-PIPS-27-9 p.27 | 1 | TC-010686 |
| BR-BUYPASS-PIPS-28-6 p.28 | 1 | TC-010704 |
| BR-BUYPASS-PIPS-29-7 p.29 | 1 | TC-010705 |
| BR-BUYPASS-PIPS-30-3 p.30 | 7 | TC-009551, TC-009555, TC-009559, TC-009562, TC-009565 |
| BR-BUYPASS-PIPS-33-1 p.33 | 1 | TC-010669 |
| BR-BUYPASS-PIPS-33-4 p.33 | 1 | TC-010669 |
| BR-BUYPASS-PIPS-34-2 p.34 | 1 | TC-010596 |
| BR-BUYPASS-PIPS-34-6 p.34 | 1 | TC-010596 |
| BR-BUYPASS-PIPS-35-2 p.35 | 1 | TC-010679 |
| BR-BUYPASS-PIPS-35-3 p.35 | 1 | TC-010679 |
| BR-BUYPASS-PIPS-35-4 p.35 | 1 | TC-010679 |
| BR-BUYPASS-PIPS-35-5 p.35 | 1 | TC-010679 |
| BR-FISERV-EMV-GUIDE-100-1 p.100 | 1 | TC-010592 |
| BR-FISERV-EMV-GUIDE-100-3 p.100 | 1 | TC-010592 |
| BR-FISERV-EMV-GUIDE-100-6 p.100 | 1 | TC-010592 |
| BR-FISERV-EMV-GUIDE-100-7 p.100 | 1 | TC-010592 |
| BR-FISERV-EMV-GUIDE-100-8 p.100 | 1 | TC-010592 |
| BR-FISERV-EMV-GUIDE-100-9 p.100 | 1 | TC-010592 |
| BR-FISERV-EMV-GUIDE-101-6 p.101 | 1 | TC-010586 |
| BR-FISERV-EMV-GUIDE-101-7 p.101 | 1 | TC-010586 |
| BR-FISERV-EMV-GUIDE-101-8 p.101 | 1 | TC-010586 |
| BR-FISERV-EMV-GUIDE-101-9 p.101 | 1 | TC-010586 |
| BR-FISERV-EMV-GUIDE-102-1 p.102 | 1 | TC-010586 |
| BR-FISERV-EMV-GUIDE-102-2 p.102 | 1 | TC-010586 |
| BR-FISERV-EMV-GUIDE-102-4 p.102 | 1 | TC-010586 |
| BR-FISERV-EMV-GUIDE-102-5 p.102 | 1 | TC-010586 |
| BR-FISERV-EMV-GUIDE-104-2 p.104 | 1 | TC-010612 |
| BR-FISERV-EMV-GUIDE-105-1 p.105 | 1 | TC-010612 |
| BR-FISERV-EMV-GUIDE-105-7 p.105 | 1 | TC-010612 |
| BR-FISERV-EMV-GUIDE-107-5 p.107 | 1 | TC-010612 |
| BR-FISERV-EMV-GUIDE-107-7 p.107 | 1 | TC-010612 |
| BR-FISERV-EMV-GUIDE-108-1 p.108 | 1 | TC-010612 |
| BR-FISERV-EMV-GUIDE-108-2 p.108 | 1 | TC-010612 |
| BR-FISERV-EMV-GUIDE-110-1 p.110 | 1 | TC-010641 |
| BR-FISERV-EMV-GUIDE-111-1 p.111 | 1 | TC-010641 |
| BR-FISERV-EMV-GUIDE-111-2 p.111 | 1 | TC-010641 |
| BR-FISERV-EMV-GUIDE-111-3 p.111 | 1 | TC-010641 |
| BR-FISERV-EMV-GUIDE-112-2 p.112 | 1 | TC-010641 |
| BR-FISERV-EMV-GUIDE-112-4 p.112 | 1 | TC-010641 |
| BR-FISERV-EMV-GUIDE-113-1 p.113 | 1 | TC-010641 |
| BR-FISERV-EMV-GUIDE-113-2 p.113 | 1 | TC-010641 |
| BR-FISERV-EMV-GUIDE-115-10 p.115 | 1 | TC-010549 |
| BR-FISERV-EMV-GUIDE-115-13 p.115 | 1 | TC-010549 |
| BR-FISERV-EMV-GUIDE-115-16 p.115 | 1 | TC-010549 |
| BR-FISERV-EMV-GUIDE-115-17 p.115 | 1 | TC-010549 |
| BR-FISERV-EMV-GUIDE-115-18 p.115 | 1 | TC-010549 |
| BR-FISERV-EMV-GUIDE-115-19 p.115 | 1 | TC-010549 |
| BR-FISERV-EMV-GUIDE-115-22 p.115 | 1 | TC-010549 |
| BR-FISERV-EMV-GUIDE-115-25 p.115 | 1 | TC-010549 |
| BR-FISERV-EMV-GUIDE-116-9 p.116 | 1 | TC-010697 |
| BR-FISERV-EMV-GUIDE-120-11 p.120 | 1 | TC-010551 |
| BR-FISERV-EMV-GUIDE-120-3 p.120 | 1 | TC-010551 |
| BR-FISERV-EMV-GUIDE-125-1 p.125 | 1 | TC-010580 |
| BR-FISERV-EMV-GUIDE-126-1 p.126 | 8 | TC-008893, TC-008935, TC-008977, TC-009017, TC-009056 |
| BR-FISERV-EMV-GUIDE-130-1 p.130 | 1 | TC-010637 |
| BR-FISERV-EMV-GUIDE-130-2 p.130 | 1 | TC-010637 |
| BR-FISERV-EMV-GUIDE-135-1 p.135 | 1 | TC-010637 |
| BR-FISERV-EMV-GUIDE-135-3 p.135 | 1 | TC-010637 |
| BR-FISERV-EMV-GUIDE-135-4 p.135 | 1 | TC-010637 |
| BR-FISERV-EMV-GUIDE-136-4 p.136 | 1 | TC-010637 |
| BR-FISERV-EMV-GUIDE-138-1 p.138 | 1 | TC-010637 |
| BR-FISERV-EMV-GUIDE-138-2 p.138 | 1 | TC-010637 |
| BR-FISERV-EMV-GUIDE-141-3 p.141 | 1 | TC-010683 |
| BR-FISERV-EMV-GUIDE-141-4 p.141 | 1 | TC-010683 |
| BR-FISERV-EMV-GUIDE-142-2 p.142 | 1 | TC-010683 |
| BR-FISERV-EMV-GUIDE-142-3 p.142 | 1 | TC-010683 |
| BR-FISERV-EMV-GUIDE-144-1 p.144 | 1 | TC-010683 |
| BR-FISERV-EMV-GUIDE-151-2 p.151 | 1 | TC-010642 |
| BR-FISERV-EMV-GUIDE-151-3 p.151 | 1 | TC-010642 |
| BR-FISERV-EMV-GUIDE-152-10 p.152 | 1 | TC-010642 |
| BR-FISERV-EMV-GUIDE-152-11 p.152 | 1 | TC-010642 |
| BR-FISERV-EMV-GUIDE-152-5 p.152 | 2 | TC-008916, TC-010642 |
| BR-FISERV-EMV-GUIDE-153-2 p.153 | 1 | TC-010642 |
| BR-FISERV-EMV-GUIDE-153-3 p.153 | 1 | TC-010642 |
| BR-FISERV-EMV-GUIDE-153-7 p.153 | 1 | TC-010642 |
| BR-FISERV-EMV-GUIDE-156-3 p.156 | 1 | TC-010693 |
| BR-FISERV-EMV-GUIDE-156-4 p.156 | 1 | TC-010693 |
| BR-FISERV-EMV-GUIDE-156-8 p.156 | 1 | TC-010693 |
| BR-FISERV-EMV-GUIDE-157-10 p.157 | 1 | TC-010693 |
| BR-FISERV-EMV-GUIDE-157-11 p.157 | 1 | TC-010693 |
| BR-FISERV-EMV-GUIDE-157-15 p.157 | 1 | TC-010693 |
| BR-FISERV-EMV-GUIDE-157-16 p.157 | 1 | TC-010693 |
| BR-FISERV-EMV-GUIDE-158-2 p.158 | 1 | TC-010693 |
| BR-FISERV-EMV-GUIDE-161-10 p.161 | 1 | TC-010643 |
| BR-FISERV-EMV-GUIDE-161-11 p.161 | 1 | TC-010643 |
| BR-FISERV-EMV-GUIDE-161-12 p.161 | 1 | TC-010608 |
| BR-FISERV-EMV-GUIDE-161-13 p.161 | 1 | TC-010608 |
| BR-FISERV-EMV-GUIDE-161-14 p.161 | 1 | TC-010608 |
| BR-FISERV-EMV-GUIDE-161-15 p.161 | 1 | TC-010643 |
| BR-FISERV-EMV-GUIDE-161-3 p.161 | 1 | TC-010643 |
| BR-FISERV-EMV-GUIDE-161-4 p.161 | 1 | TC-010643 |
| BR-FISERV-EMV-GUIDE-161-5 p.161 | 1 | TC-010608 |
| BR-FISERV-EMV-GUIDE-161-6 p.161 | 1 | TC-010643 |
| BR-FISERV-EMV-GUIDE-161-7 p.161 | 1 | TC-010643 |
| BR-FISERV-EMV-GUIDE-161-8 p.161 | 1 | TC-010643 |
| BR-FISERV-EMV-GUIDE-161-9 p.161 | 1 | TC-010608 |
| BR-FISERV-EMV-GUIDE-163-14 p.163 | 1 | TC-010690 |
| BR-FISERV-EMV-GUIDE-163-15 p.163 | 1 | TC-010690 |
| BR-FISERV-EMV-GUIDE-163-3 p.163 | 1 | TC-010690 |
| BR-FISERV-EMV-GUIDE-163-4 p.163 | 1 | TC-010690 |
| BR-FISERV-EMV-GUIDE-163-5 p.163 | 1 | TC-010690 |
| BR-FISERV-EMV-GUIDE-163-6 p.163 | 1 | TC-010690 |
| BR-FISERV-EMV-GUIDE-163-7 p.163 | 1 | TC-010690 |
| BR-FISERV-EMV-GUIDE-163-9 p.163 | 1 | TC-010690 |
| BR-FISERV-EMV-GUIDE-169-3 p.169 | 1 | TC-010684 |
| BR-FISERV-EMV-GUIDE-169-6 p.169 | 1 | TC-010684 |
| BR-FISERV-EMV-GUIDE-173-2 p.173 | 1 | TC-010684 |
| BR-FISERV-EMV-GUIDE-175-3 p.175 | 1 | TC-010684 |
| BR-FISERV-EMV-GUIDE-176-4 p.176 | 6 | TC-008889, TC-008931, TC-009552, TC-009556, TC-009598 |
| BR-FISERV-EMV-GUIDE-176-5 p.176 | 1 | TC-010684 |
| BR-FISERV-EMV-GUIDE-178-3 p.178 | 1 | TC-010664 |
| BR-FISERV-EMV-GUIDE-178-4 p.178 | 1 | TC-010664 |
| BR-FISERV-EMV-GUIDE-183-2 p.183 | 1 | TC-010645 |
| BR-FISERV-EMV-GUIDE-183-3 p.183 | 1 | TC-010645 |
| BR-FISERV-EMV-GUIDE-183-7 p.183 | 1 | TC-010645 |
| BR-FISERV-EMV-GUIDE-186-1 p.186 | 1 | TC-010645 |
| BR-FISERV-EMV-GUIDE-186-3 p.186 | 1 | TC-010645 |
| BR-FISERV-EMV-GUIDE-186-6 p.186 | 1 | TC-010645 |
| BR-FISERV-EMV-GUIDE-186-7 p.186 | 1 | TC-010645 |
| BR-FISERV-EMV-GUIDE-195-2 p.195 | 1 | TC-010554 |
| BR-FISERV-EMV-GUIDE-195-3 p.195 | 1 | TC-010645 |
| BR-FISERV-EMV-GUIDE-199-6 p.199 | 1 | TC-010666 |
| BR-FISERV-EMV-GUIDE-199-7 p.199 | 1 | TC-010666 |
| BR-FISERV-EMV-GUIDE-26-1 p.26 | 1 | TC-010646 |
| BR-FISERV-EMV-GUIDE-26-2 p.26 | 1 | TC-010646 |
| BR-FISERV-EMV-GUIDE-26-3 p.26 | 1 | TC-010646 |
| BR-FISERV-EMV-GUIDE-26-4 p.26 | 1 | TC-010646 |
| BR-FISERV-EMV-GUIDE-29-1 p.29 | 1 | TC-010646 |
| BR-FISERV-EMV-GUIDE-34-3 p.34 | 1 | TC-010646 |
| BR-FISERV-EMV-GUIDE-34-5 p.34 | 1 | TC-010646 |
| BR-FISERV-EMV-GUIDE-34-7 p.34 | 1 | TC-010646 |
| BR-FISERV-EMV-GUIDE-37-1 p.37 | 1 | TC-009727 |
| BR-FISERV-EMV-GUIDE-37-2 p.37 | 1 | TC-010600 |
| BR-FISERV-EMV-GUIDE-37-8 p.37 | 1 | TC-010600 |
| BR-FISERV-EMV-GUIDE-37-9 p.37 | 1 | TC-010708 |
| BR-FISERV-EMV-GUIDE-39-5 p.39 | 1 | TC-010600 |
| BR-FISERV-EMV-GUIDE-39-8 p.39 | 1 | TC-009727 |
| BR-FISERV-EMV-GUIDE-39-9 p.39 | 1 | TC-009727 |
| BR-FISERV-EMV-GUIDE-40-1 p.40 | 1 | TC-009727 |
| BR-FISERV-EMV-GUIDE-42-1 p.42 | 1 | TC-010649 |
| BR-FISERV-EMV-GUIDE-42-2 p.42 | 1 | TC-010649 |
| BR-FISERV-EMV-GUIDE-42-3 p.42 | 1 | TC-010649 |
| BR-FISERV-EMV-GUIDE-42-4 p.42 | 1 | TC-010649 |
| BR-FISERV-EMV-GUIDE-42-5 p.42 | 1 | TC-010649 |
| BR-FISERV-EMV-GUIDE-42-6 p.42 | 1 | TC-010649 |
| BR-FISERV-EMV-GUIDE-43-4 p.43 | 1 | TC-010649 |
| BR-FISERV-EMV-GUIDE-43-5 p.43 | 1 | TC-010649 |
| BR-FISERV-EMV-GUIDE-43-7 p.43 | 1 | TC-010575 |
| BR-FISERV-EMV-GUIDE-46-4 p.46 | 1 | TC-010650 |
| BR-FISERV-EMV-GUIDE-48-2 p.48 | 1 | TC-010650 |
| BR-FISERV-EMV-GUIDE-48-5 p.48 | 1 | TC-010604 |
| BR-FISERV-EMV-GUIDE-49-2 p.49 | 8 | TC-008872, TC-008915, TC-008940, TC-008980, TC-009019 |
| BR-FISERV-EMV-GUIDE-49-5 p.49 | 1 | TC-010650 |
| BR-FISERV-EMV-GUIDE-49-6 p.49 | 1 | TC-010650 |
| BR-FISERV-EMV-GUIDE-49-7 p.49 | 1 | TC-010650 |
| BR-FISERV-EMV-GUIDE-50-1 p.50 | 1 | TC-010650 |
| BR-FISERV-EMV-GUIDE-50-2 p.50 | 8 | TC-008872, TC-008915, TC-008940, TC-008980, TC-009019 |
| BR-FISERV-EMV-GUIDE-50-3 p.50 | 7 | TC-008872, TC-008915, TC-008940, TC-008980, TC-009019 |
| BR-FISERV-EMV-GUIDE-50-4 p.50 | 1 | TC-010604 |
| BR-FISERV-EMV-GUIDE-50-5 p.50 | 7 | TC-008886, TC-008916, TC-008973, TC-009013, TC-009052 |
| BR-FISERV-EMV-GUIDE-50-6 p.50 | 1 | TC-010604 |
| BR-FISERV-EMV-GUIDE-51-6 p.51 | 1 | TC-010651 |
| BR-FISERV-EMV-GUIDE-51-8 p.51 | 1 | TC-010651 |
| BR-FISERV-EMV-GUIDE-52-1 p.52 | 1 | TC-010651 |
| BR-FISERV-EMV-GUIDE-53-1 p.53 | 1 | TC-010651 |
| BR-FISERV-EMV-GUIDE-54-2 p.54 | 1 | TC-010651 |
| BR-FISERV-EMV-GUIDE-54-3 p.54 | 1 | TC-010651 |
| BR-FISERV-EMV-GUIDE-54-4 p.54 | 1 | TC-010651 |
| BR-FISERV-EMV-GUIDE-54-6 p.54 | 1 | TC-010573 |
| BR-FISERV-EMV-GUIDE-54-9 p.54 | 1 | TC-010604 |
| BR-FISERV-EMV-GUIDE-55-1 p.55 | 2 | TC-008888, TC-008930 |
| BR-FISERV-EMV-GUIDE-56-10 p.56 | 1 | TC-010651 |
| BR-FISERV-EMV-GUIDE-56-14 p.56 | 1 | TC-009718 |
| BR-FISERV-EMV-GUIDE-56-7 p.56 | 1 | TC-010639 |
| BR-FISERV-EMV-GUIDE-56-8 p.56 | 1 | TC-010639 |
| BR-FISERV-EMV-GUIDE-56-9 p.56 | 1 | TC-010639 |
| BR-FISERV-EMV-GUIDE-58-11 p.58 | 1 | TC-010639 |
| BR-FISERV-EMV-GUIDE-58-2 p.58 | 1 | TC-010639 |
| BR-FISERV-EMV-GUIDE-58-3 p.58 | 1 | TC-010639 |
| BR-FISERV-EMV-GUIDE-58-5 p.58 | 1 | TC-010639 |
| BR-FISERV-EMV-GUIDE-58-8 p.58 | 6 | TC-008889, TC-008931, TC-009552, TC-009556, TC-009598 |
| BR-FISERV-EMV-GUIDE-59-1 p.59 | 1 | TC-010639 |
| BR-FISERV-EMV-GUIDE-63-4 p.63 | 6 | TC-008889, TC-008931, TC-009552, TC-009556, TC-009598 |
| BR-FISERV-EMV-GUIDE-63-6 p.63 | 1 | TC-010652 |
| BR-FISERV-EMV-GUIDE-63-7 p.63 | 1 | TC-010652 |
| BR-FISERV-EMV-GUIDE-63-8 p.63 | 1 | TC-010652 |
| BR-FISERV-EMV-GUIDE-64-7 p.64 | 1 | TC-010652 |
| BR-FISERV-EMV-GUIDE-64-8 p.64 | 1 | TC-010652 |
| BR-FISERV-EMV-GUIDE-64-9 p.64 | 1 | TC-010652 |
| BR-FISERV-EMV-GUIDE-65-1 p.65 | 1 | TC-010652 |
| BR-FISERV-EMV-GUIDE-66-3 p.66 | 1 | TC-010652 |
| BR-FISERV-EMV-GUIDE-67-5 p.67 | 1 | TC-010653 |
| BR-FISERV-EMV-GUIDE-67-7 p.67 | 1 | TC-010653 |
| BR-FISERV-EMV-GUIDE-68-10 p.68 | 1 | TC-010653 |
| BR-FISERV-EMV-GUIDE-68-11 p.68 | 1 | TC-010653 |
| BR-FISERV-EMV-GUIDE-68-6 p.68 | 1 | TC-010653 |
| BR-FISERV-EMV-GUIDE-68-9 p.68 | 1 | TC-010653 |
| BR-FISERV-EMV-GUIDE-69-3 p.69 | 1 | TC-010653 |
| BR-FISERV-EMV-GUIDE-69-4 p.69 | 9 | TC-008854, TC-008897, TC-008940, TC-008980, TC-009019 |
| BR-FISERV-EMV-GUIDE-70-8 p.70 | 1 | TC-010654 |
| BR-FISERV-EMV-GUIDE-70-9 p.70 | 1 | TC-010654 |
| BR-FISERV-EMV-GUIDE-71-1 p.71 | 1 | TC-010654 |
| BR-FISERV-EMV-GUIDE-71-4 p.71 | 1 | TC-010654 |
| BR-FISERV-EMV-GUIDE-71-5 p.71 | 1 | TC-010654 |
| BR-FISERV-EMV-GUIDE-71-6 p.71 | 1 | TC-010654 |
| BR-FISERV-EMV-GUIDE-71-7 p.71 | 1 | TC-010654 |
| BR-FISERV-EMV-GUIDE-71-8 p.71 | 1 | TC-010654 |
| BR-FISERV-EMV-GUIDE-72-5 p.72 | 1 | TC-010655 |
| BR-FISERV-EMV-GUIDE-72-6 p.72 | 1 | TC-010655 |
| BR-FISERV-EMV-GUIDE-72-7 p.72 | 1 | TC-010655 |
| BR-FISERV-EMV-GUIDE-72-9 p.72 | 1 | TC-010655 |
| BR-FISERV-EMV-GUIDE-73-3 p.73 | 1 | TC-010655 |
| BR-FISERV-EMV-GUIDE-73-4 p.73 | 1 | TC-010655 |
| BR-FISERV-EMV-GUIDE-73-5 p.73 | 1 | TC-010655 |
| BR-FISERV-EMV-GUIDE-73-6 p.73 | 1 | TC-010655 |
| BR-FISERV-EMV-GUIDE-74-4 p.74 | 1 | TC-010574 |
| BR-FISERV-EMV-GUIDE-74-6 p.74 | 1 | TC-010577 |
| BR-FISERV-EMV-GUIDE-74-7 p.74 | 1 | TC-009719 |
| BR-FISERV-EMV-GUIDE-75-5 p.75 | 1 | TC-010656 |
| BR-FISERV-EMV-GUIDE-76-11 p.76 | 1 | TC-010656 |
| BR-FISERV-EMV-GUIDE-76-3 p.76 | 1 | TC-010611 |
| BR-FISERV-EMV-GUIDE-76-4 p.76 | 1 | TC-010611 |
| BR-FISERV-EMV-GUIDE-76-5 p.76 | 4 | TC-008860, TC-008903, TC-009680, TC-009686 |
| BR-FISERV-EMV-GUIDE-76-6 p.76 | 8 | TC-008854, TC-008897, TC-008940, TC-008980, TC-009019 |
| BR-FISERV-EMV-GUIDE-77-2 p.77 | 4 | TC-008860, TC-008903, TC-009680, TC-009686 |
| BR-FISERV-EMV-GUIDE-77-3 p.77 | 1 | TC-010656 |
| BR-FISERV-EMV-GUIDE-77-4 p.77 | 1 | TC-010611 |
| BR-FISERV-EMV-GUIDE-77-5 p.77 | 1 | TC-009727 |
| BR-FISERV-EMV-GUIDE-78-2 p.78 | 4 | TC-008860, TC-008903, TC-009680, TC-009686 |
| BR-FISERV-EMV-GUIDE-78-4 p.78 | 1 | TC-010656 |
| BR-FISERV-EMV-GUIDE-79-3 p.79 | 1 | TC-010656 |
| BR-FISERV-EMV-GUIDE-79-4 p.79 | 1 | TC-010656 |
| BR-FISERV-EMV-GUIDE-79-5 p.79 | 1 | TC-010656 |
| BR-FISERV-EMV-GUIDE-80-1 p.80 | 1 | TC-009732 |
| BR-FISERV-EMV-GUIDE-80-5 p.80 | 1 | TC-010611 |
| BR-FISERV-EMV-GUIDE-81-2 p.81 | 1 | TC-010656 |
| BR-FISERV-EMV-GUIDE-84-6 p.84 | 1 | TC-010611 |
| BR-FISERV-EMV-GUIDE-87-2 p.87 | 7 | TC-008886, TC-008916, TC-008973, TC-009013, TC-009052 |
| BR-FISERV-EMV-GUIDE-87-6 p.87 | 1 | TC-009719 |
| BR-FISERV-EMV-GUIDE-87-8 p.87 | 1 | TC-010571 |
| BR-FISERV-EMV-GUIDE-88-14 p.88 | 1 | TC-010576 |
| BR-FISERV-EMV-GUIDE-94-1 p.94 | 1 | TC-010640 |
| BR-FISERV-EMV-GUIDE-94-4 p.94 | 1 | TC-009728 |
| BR-FISERV-EMV-GUIDE-95-1 p.95 | 1 | TC-010640 |
| BR-FISERV-EMV-GUIDE-95-2 p.95 | 1 | TC-010584 |
| BR-FISERV-EMV-GUIDE-96-1 p.96 | 1 | TC-010583 |
| BR-FISERV-EMV-GUIDE-96-3 p.96 | 1 | TC-010640 |
| BR-FISERV-EMV-GUIDE-96-4 p.96 | 1 | TC-009727 |
| BR-FISERV-EMV-GUIDE-98-1 p.98 | 1 | TC-010640 |
| BR-FISERV-EMV-GUIDE-98-2 p.98 | 1 | TC-010640 |
| BR-FISERV-EMV-GUIDE-98-3 p.98 | 1 | TC-010640 |
| BR-FISERV-EMV-GUIDE-98-4 p.98 | 1 | TC-010592 |
| BR-FISERV-EMV-GUIDE-98-5 p.98 | 1 | TC-010592 |
| BR-FISERV-EMV-GUIDE-99-1 p.99 | 1 | TC-010640 |
| BR-FISERV-EMV-GUIDE-99-2 p.99 | 1 | TC-010640 |

## Reverse index - test data file -> test case

2290 files; the full list is in `traceability/test_data_index.csv`.

