# Acormida (BP PayPoint) Fleet run 65BR-27-11: defect demo sheet for the BA review

> <!-- ATL105-KB:EASY-READ --> **Easier to read:** [Acormida_(BP_PayPoint)_Fleet_Defect_Sheet_Easy_Read.md](Acormida_%28BP_PayPoint%29_Fleet_Defect_Sheet_Easy_Read.md) lists only the defects, each with one example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 2026-3 PDF page to check it by hand. This sheet keeps the full technical detail.

## Purpose and scope

This sheet validates the AI-generated run `acormida_bp_paypoint_fleet` (main run, 378 test cases) with the ATL105 validator and the ATL105 v2026-5 knowledge base. It shows what changed since the previous recorded run, every defect the validator finds with all affected test cases, and the actual and expected test data of representative test cases. Every finding was produced by the ATL105 validator from the test case definitions and their test data files, every ATL105 text quoted here was found word for word on its PDF page, and every compendium rule cited was checked against the knowledge base.

| Item | Value |
|---|---|
| Run | [acormida_bp_paypoint_fleet](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/) - MasterCard Credit run of 27 Nov 2026, build `atl105-full-generated-16d5b2dd0f` (only this run was used; its files were checked against the run's own MANIFEST.json - see the appendix) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf` |
| Test cases | [TC-024267](#tc-024267), [TC-024300](#tc-024300), [TC-024195](#tc-024195), [TC-024333](#tc-024333), [TC-024567](#tc-024567), [TC-024577](#tc-024577), [TC-024396](#tc-024396), [TC-024409](#tc-024409), [TC-024218](#tc-024218), [TC-024182](#tc-024182), [TC-024212](#tc-024212), [TC-024219](#tc-024219), [TC-024321](#tc-024321), [TC-024196](#tc-024196), [TC-024201](#tc-024201), [TC-024472](#tc-024472) |
| AI result | FAIL 16 |
| Readiness | 16 `pending_sme` |

- **TC** = test case: what the test says it will exercise (`test_cases.jsonl`, one test case per line).
- **TD** = test data: the request prepared for transmission to the host (`test_data/TD-TC-....json`).
- **DS** = data segment (Segment 100, 111, ...); **on the wire** = actually included in the transmitted request.
- **Element** = ATL105 data element (Chapter 13); **Table** = Variable Information table in Segment 111 (Appendix I).
- **FAIL** = must be fixed; **BLOCKED** = cannot run until a client or run-time value is supplied; **REVIEW** = to correct or to confirm with BUYPASS.

These are composition defects in the delivered test cases and test data, found by reading them against ATL105 - not observed production failures. No host transactions were executed for this review.

## What changed since the 27-11 run

The same validator (same ATL105 rules) was run on the 27-11 run (`mastercard_Credit_27_11_24`, 839 test cases, 1,440 test data files: FAIL 34 · BLOCKED 804 · REVIEW 1) and on this run (378 test cases, 619 test data files: FAIL 376 · BLOCKED 2), so the counts below can be compared. Both runs are recorded in the ATL105 knowledge base (run keys `mastercard_Credit_27_11_24:main:20261127-171107-62a3bc` and `acormida_bp_paypoint_fleet:main:20261130-172244-390606`). A regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.

### Defects the BA logged in earlier runs

| Logged defect | Defect id | What this run does | Status |
|---|---|---|---|
| BA review 19-11-2026 (GST) - Tax Type 1 = GST claimed but not sent (logged on the 16-11 run; still open in the 20-11 run, now on Purchase/Capture) | C-10 | no C-10 for 'Tax Type 1 = GST' in this run | **Not found in this run** - confirm it is fixed |
| BA review 16/19-11-2026 (Table 048 not sent, AI-team register N17-01) - Table 048 MasterCard Authentication Data claimed but not sent; fixed in the 20-11 run (now sent) | C-10 | no C-10 for 'Table 048' in this run | **Not found in this run** - confirm it is fixed |
| BA review 16/19-11-2026 (Table 048) - now sent, scope to confirm - Table 048 is now sent, but on POS purchases; ATL105 applies it to e-commerce 3-D Secure - confirm with BUYPASS | C-12 | no C-12 in this run | **Not found in this run** - confirm it is fixed |
| BA review 19-11-2026 (AVS Table 003 missing) - AVS information expected but no Table 003 sent; fixed in the 20-11 run (Table 003 waits for the client's AVS card data) | C-11 | no C-11 in this run | **Not found in this run** - confirm it is fixed |
| AI-team register N17-03 (Approval Number on an original Authorization Only) - Approval Number sent on an original Authorization Only; fixed in the 20-11 run | D-02 | no D-02 in this run | **Not found in this run** - confirm it is fixed |
| BA review 19-11-2026 (Segment 108) - Negative test premise not in ATL105 (Segment 108 left out although not required, TC-038607); that test is gone in 20-11, the defect type remains | C-02 | 3 test case(s) still have C-02 | **Still open** |
| BA review 19-11-2026 (AVS Table 003 missing) - fixed: Table 003 now waits for client data - AVS tests now carry Table 003 in Segment 111 with the client's AVS data still to supply; the tests are correctly not ready | I-03 | no I-03 for 'Table 003' in this run | **Not found in this run** - confirm it is fixed |

### Every defect kind - 27-11 run against this run (test cases with the finding)

| Id | Defect | Kind | 27-11 (839 TCs) | this run (378 TCs) | Change |
|---|---|---|---:|---:|---|
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | Test data defect | 28 | 18 | fewer |
| D-09 | A negative test breaks more than the one rule it is meant to break | Test data defect | 3 | 116 | more |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | Test data defect | 11 | 260 | more |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | Test data defect | 4 | 0 | **fixed** |
| D-16 | Follow-on step sends the keyed card's MMYY expiry instead of YYMM | Test data defect | 0 | 59 | **new** |
| C-02 | Negative test premise contradicts ATL105 (the rule it claims to break does not exist) | Test case defect | 0 | 3 | **new** |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | Test case issue to correct | 299 | 114 | fewer |
| Q-02 | Quote is on a different page than cited | Citation issue | 1 | 0 | **fixed** |
| Q-03 | Quote is not word-for-word | Citation issue | 44 | 35 | fewer |
| Q-04 | Citation or device checkpoint from an unrelated section or document | Citation issue | 51 | 0 | **fixed** |
| I-01 | Terminal Identifier is a generated placeholder | Awaiting client input / run-time value | 838 | 377 | fewer |
| I-04 | EMV chip data is generated, not from a card / simulator | Awaiting client input / run-time value | 243 | 0 | **fixed** |
| I-05 | Totals Request device versions are generated placeholders | Awaiting client input / run-time value | 74 | 36 | fewer |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | Awaiting client input / run-time value | 102 | 36 | fewer |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | To confirm with BUYPASS / SME | 49 | 26 | fewer |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | To confirm with BUYPASS / SME | 95 | 50 | fewer |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | To confirm with BUYPASS / SME | 10 | 6 | fewer |
| S-05 | Other points to confirm | To confirm with BUYPASS / SME | 86 | 0 | **fixed** |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | To confirm with BUYPASS / SME | 8 | 6 | fewer |

New in this run: **C-02**, **D-16**. Gone: D-13, I-04, Q-02, Q-04, S-05.

### Declared stand-in values

This run declares its run-time links and client values in `test_data_meta/<file>.meta.json` (`valueSubstitutions`), as its DELIVERY_CONTRACT.md describes: the test data carries a format-valid stand-in and the sidecar names what replaces it. 78 findings of checks that only compare the declared stand-in with the test case's placeholder (or with the original step) are reported as I-11 (run-time link) or I-12 (client value) - awaiting values, not defects (decision recorded in the knowledge base); each keeps the validator's own text. The AI review checks one example of each kind ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part E).

| Validator finding | Rule | Declared as | Reported as | Findings |
|---|---|---|---|---:|
| D-09 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 73 |
| D-06 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 5 |

## Defects in this sheet

**In the run** = test cases of the whole run (378) with the defect; **shown** = test cases of this sheet. Each defect section lists every affected test case of the run.

| Defect | In the run | Shown | Kind | Defect id | Priority |
|---|---:|---:|---|---|---|
| [1. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#d1) | 59 | 3 | Test data defect | D-16 (new in this run (0 test cases in 27-11)) | High |
| [2. Other negative tests that break a second rule besides the one under test](#d2) | 116 | 8 | Test data defect | D-09 (also in 27-11 (3 test cases)) | High |
| [3. Totals Request does not match the transactions of the flow](#d3) | 18 | 2 | Test data defect | D-01 (also in 27-11 (28 test cases)) | High |
| [4. Negative tests whose premise is not in ATL105 - the expected decline is not justified](#d4) | 3 | 2 | Test case defect | C-02 (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11)) | High |
| [5. The Terminal Identifier is a generated placeholder, yet the test cases are marked ready](#d5) | 377 | 16 | Awaiting client input / run-time value | I-01 (also in 27-11 (838 test cases)) | High |
| [6. Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)](#d6) | 260 | 8 | Test data defect | D-11 (also in 27-11 (11 test cases)) | High |
| [7. 'Different terminal' negative tests use a terminal BUYPASS does not know](#d7) | 26 | 1 | To confirm with BUYPASS / SME | C-07 (also in 27-11 (49 test cases)) | Medium |
| [8. Expiry format for stored credentials (entry mode 10) not stated](#d8) | 50 | 3 | To confirm with BUYPASS / SME | S-01 (also in 27-11 (95 test cases)) | Medium |
| [9. Totals Request device versions are generated placeholders](#d9) | 36 | 4 | Awaiting client input / run-time value | I-05 (also in 27-11 (74 test cases)) | Medium |
| [10. Totals: Authorization Only (AO) bucket after the flow](#d10) | 6 | 2 | To confirm with BUYPASS / SME | S-02 (also in 27-11 (10 test cases)) | Medium |
| [11. Expected Response Code not stated for a step, or several codes accepted](#d11) | 114 | 3 | Test case issue to correct | C-04 (also in 27-11 (299 test cases)) | Medium |
| [12. Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)](#d12) | 36 | 1 | Awaiting client input / run-time value | I-12 (also in 27-11 (102 test cases)) | Medium |
| [13. Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts](#d13) | 6 | 1 | To confirm with BUYPASS / SME | S-06 (also in 27-11 (8 test cases)) | Medium |
| [14. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#d14) | 35 | 3 | Citation issue | Q-03 (also in 27-11 (95 test cases)) | Low |

<a id="d1"></a>

## Defect 1: Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Priority:** High · **Kind:** Test data defect · **Test cases:** 3 shown (59 in the run) · **Defect id:** D-16 (new in this run (0 test cases in 27-11))

<details><summary>All 59 test cases of the run with this defect (click to expand)</summary>

[TC-024267](#tc-024267), [TC-024268](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L77), [TC-024269](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L78), [TC-024270](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L79), [TC-024276](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L84), [TC-024277](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L85), [TC-024278](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L86), [TC-024279](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L87), [TC-024280](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L88), [TC-024281](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L89), [TC-024282](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L90), [TC-024283](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L91), [TC-024300](#tc-024300), [TC-024301](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L106), [TC-024302](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L107), [TC-024303](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L108), [TC-024309](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L113), [TC-024310](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L114), [TC-024311](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L115), [TC-024312](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L116), [TC-024313](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L117), [TC-024314](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L118), [TC-024315](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L119), [TC-024316](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L120), [TC-024333](#tc-024333), [TC-024334](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L135), [TC-024335](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L136), [TC-024336](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L137), [TC-024340](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L141), [TC-024341](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L142), [TC-024342](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L143), [TC-024343](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L144), [TC-024344](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L145), [TC-024345](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L146), [TC-024346](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L147), [TC-024347](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L148), [TC-024418](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L211), [TC-024419](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L212), [TC-024431](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L223), [TC-024432](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L224), [TC-024444](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L235), [TC-024445](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L236), [TC-024485](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L273), [TC-024486](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L274), [TC-024487](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L275), [TC-024488](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L276), [TC-024489](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L277), [TC-024494](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L281), [TC-024495](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L282), [TC-024496](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L283), [TC-024497](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L284), [TC-024498](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L285), [TC-024503](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L289), [TC-024504](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L290), [TC-024505](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L291), [TC-024506](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L292), [TC-024507](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L293), [TC-024532](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L316), [TC-024535](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L319)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-024267](#tc-024267) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L76)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-024267.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024267.step1.purchase.json), [TD-TC-024267.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024267.step2.reversal.json) |
| [TC-024300](#tc-024300) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L105)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-024300.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024300.step1.purchase.json), [TD-TC-024300.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024300.step2.reversal.json) |
| [TC-024333](#tc-024333) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L134)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-024333.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024333.step1.purchase.json), [TD-TC-024333.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024333.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-024267 | 2 | [TD-TC-024267.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024267.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0229` | Card Discretionary Block Data is not valid |
| TC-024300 | 2 | [TD-TC-024300.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024300.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0130` | Card Discretionary Block Data is not valid |
| TC-024333 | 2 | [TD-TC-024333.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024333.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0829` | Card Discretionary Block Data is not valid |

### Expected behavior

- `CardDiscretionaryBlockData` = `2902` - the expiry as YYMM (the original's MMYY `0229` with month and year swapped), as every follow-on transaction sends it.

### Why this is a defect

- Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0229' (February 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2902'; the file repeats '0229', which read as YYMM is month '29' - not a valid month.
- Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0130' (January 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3001'; the file repeats '0130', which read as YYMM is month '30' - not a valid month.
- Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0829' (August 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2908'; the file repeats '0829', which read as YYMM is month '29' - not a valid month.

**BA explanation:** "A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend."

### Acceptance criteria

- Every follow-on step of a keyed original (Table 005 entry mode 01) sends the expiry as YYMM: month and year of the original's MMYY swapped (0131 -> 3101).
- The Segment 100 length does not change (4 characters either way).
- A regression check compares the follow-on expiry with the original's MMYY.

**Specification reference (ATL105, word for word):**

- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." ([ATL105 text line 4564](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4564))
- Section 10.1.1.2 Track Support, PDF p.81 (printed 10-2): "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." ([ATL105 text line 4062](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4062))

**Test data excerpt - [TC-024267](#tc-024267), step 2, `TD-TC-024267.step2.reversal.json` (selected fields, actual then expected):**

```jsonc
// actual - line 15
"CardDiscretionaryBlockData": "0229",
// expected
"CardDiscretionaryBlockData": "2902",  // INFO: the wire message sends AccountNumber '=' this value: 5532841935541998=0229; D-16: expiry as YYMM - the original's MMYY 0229 with month and year swapped (follow-on transaction, Section 10.1.8.2)
```

<a id="d2"></a>

## Defect 2: Other negative tests that break a second rule besides the one under test

**Priority:** High · **Kind:** Test data defect · **Test cases:** 8 shown (116 in the run) · **Defect id:** D-09 (also in 27-11 (3 test cases))

<details><summary>All 116 test cases of the run with this defect (click to expand)</summary>

[TC-024195](#tc-024195), [TC-024196](#tc-024196), [TC-024197](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L14), [TC-024198](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L15), [TC-024206](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L22), [TC-024207](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L23), [TC-024218](#tc-024218), [TC-024220](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L35), [TC-024234](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L47), [TC-024235](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L48), [TC-024236](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L49), [TC-024237](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L50), [TC-024245](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L57), [TC-024246](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L58), [TC-024267](#tc-024267), [TC-024268](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L77), [TC-024269](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L78), [TC-024270](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L79), [TC-024278](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L86), [TC-024279](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L87), [TC-024300](#tc-024300), [TC-024301](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L106), [TC-024302](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L107), [TC-024303](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L108), [TC-024311](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L115), [TC-024312](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L116), [TC-024333](#tc-024333), [TC-024334](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L135), [TC-024335](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L136), [TC-024336](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L137), [TC-024342](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L143), [TC-024343](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L144), [TC-024366](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L163), [TC-024367](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L164), [TC-024368](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L165), [TC-024369](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L166), [TC-024377](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L173), [TC-024378](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L174), [TC-024389](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L184), [TC-024390](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L185), [TC-024399](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L193), [TC-024400](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L194), [TC-024402](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L196), [TC-024403](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L197), [TC-024412](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L205), [TC-024413](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L206), [TC-024415](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L208), [TC-024416](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L209), [TC-024425](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L217), [TC-024426](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L218), [TC-024428](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L220), [TC-024429](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L221), [TC-024438](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L229), [TC-024439](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L230), [TC-024441](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L232), [TC-024442](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L233), [TC-024450](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L241), [TC-024451](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L242), [TC-024453](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L244), [TC-024454](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L245), [TC-024463](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L253), [TC-024464](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L254), [TC-024467](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L257), [TC-024468](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L258), [TC-024470](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L260), [TC-024474](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L263), [TC-024476](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L265), [TC-024477](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L266), [TC-024479](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L268), [TC-024483](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L271), [TC-024485](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L273), [TC-024486](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L274), [TC-024488](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L276), [TC-024492](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L279), [TC-024494](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L281), [TC-024495](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L282), [TC-024497](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L284), [TC-024501](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L287), [TC-024503](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L289), [TC-024504](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L290), [TC-024506](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L292), [TC-024509](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L295), [TC-024511](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L297), [TC-024512](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L298), [TC-024514](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L300), [TC-024518](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L303), [TC-024526](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L310), [TC-024527](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L311), [TC-024529](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L313), [TC-024530](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L314), [TC-024532](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L316), [TC-024533](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L317), [TC-024535](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L319), [TC-024536](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L320), [TC-024538](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L322), [TC-024539](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L323), [TC-024542](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L326), [TC-024545](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L329), [TC-024548](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L332), [TC-024551](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L335), [TC-024554](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L338), [TC-024561](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L344), [TC-024562](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L345), [TC-024563](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L346), [TC-024564](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L347), [TC-024565](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L348), [TC-024566](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L349), [TC-024567](#tc-024567), [TC-024568](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L351), [TC-024569](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L352), [TC-024570](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L353), [TC-024571](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L354), [TC-024572](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L355), [TC-024573](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L356), [TC-024576](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L359), [TC-024577](#tc-024577)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-024267](#tc-024267) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L76)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-024267.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024267.step1.purchase.json), [TD-TC-024267.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024267.step2.reversal.json) |
| [TC-024300](#tc-024300) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L105)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-024300.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024300.step1.purchase.json), [TD-TC-024300.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024300.step2.reversal.json) |
| [TC-024195](#tc-024195) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L12)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-024195.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024195.step1.purchase.json), [TD-TC-024195.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024195.step2.reversal.json) |
| [TC-024333](#tc-024333) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L134)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-024333.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024333.step1.purchase.json), [TD-TC-024333.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024333.step2.reversal.json) |
| [TC-024567](#tc-024567) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L350)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Partial Approval Indicator one byte over its documented maximum length (1) → declined | Partial Approval Indicator one byte over its documented maximum length (1) | [TD-TC-024567.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024567.json) |
| [TC-024577](#tc-024577) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L360)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined | Enhanced Fleet Request (segment 145) omitted where p.561 requires it | [TD-TC-024577.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024577.json) |
| [TC-024218](#tc-024218) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L33)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Acormida (BP PayPoint) Fleet card (transaction not supported) -> declined | [TD-TC-024218.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024218.json) |
| [TC-024196](#tc-024196) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L13)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-024196.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024196.step1.purchase.json), [TD-TC-024196.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024196.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-024267 | 1 | [TD-TC-024267.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024267.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0001` | Prompt Code is not valid |
| TC-024267 | 2 | [TD-TC-024267.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024267.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8001` | Prompt Code is not valid |
| TC-024300 | 1 | [TD-TC-024300.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024300.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0001` | Prompt Code is not valid |
| TC-024300 | 2 | [TD-TC-024300.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024300.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8001` | Prompt Code is not valid |
| TC-024195 | 1 | [TD-TC-024195.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024195.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0001` | Prompt Code is not valid |
| TC-024195 | 2 | [TD-TC-024195.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024195.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8001` | Prompt Code is not valid |
| TC-024333 | 1 | [TD-TC-024333.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024333.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0001` | Prompt Code is not valid |
| TC-024333 | 1 | [TD-TC-024333.step1.purchase.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024333.step1.purchase.json#L58) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-024333 | 2 | [TD-TC-024333.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024333.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8001` | Prompt Code is not valid |
| TC-024333 | 2 | [TD-TC-024333.step2.reversal.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024333.step2.reversal.json#L58) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-024567 | 1 | [TD-TC-024567.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024567.json#L10) → `Standard Message Data Segment → PromptCode` | `3001` | Prompt Code is not valid |
| TC-024567 | 1 | [TD-TC-024567.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024567.json#L58) → `Variable Information Data Segment → VariableInformationSection[0]` | `021` | Table 005 value is not valid |
| TC-024577 | 1 | [TD-TC-024577.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024577.json#L10) → `Standard Message Data Segment → PromptCode` | `0001` | Prompt Code is not valid |
| TC-024577 | 1 | [TD-TC-024577.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024577.json#L58) → `Variable Information Data Segment` | `tables sent: 005, 031` | Table 030 (POS Condition Code) is missing |
| TC-024577 | 1 | [TD-TC-024577.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024577.json#L58) → `Variable Information Data Segment` | `tables sent: 005, 031` | The Credential on File indicators are missing |
| TC-024218 | 1 | [TD-TC-024218.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024218.json#L10) → `Standard Message Data Segment → PromptCode` | `C001` | Prompt Code is not valid |
| TC-024196 | 1 | [TD-TC-024196.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024196.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0001` | Prompt Code is not valid |
| TC-024196 | 2 | [TD-TC-024196.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024196.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8001` | Prompt Code is not valid |

### Expected behavior

- A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
- A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E.
- Add Table 056 sub-table 09 (MasterCard MIT/CIT category).
- A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '001' = see Appendix E.
- 021
- Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.
- Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).
- A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '001' = see Appendix E.

### Why this is a defect

- '0001' has Card Type '001', not 020 (Credit).
- Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category).
- '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90).
- This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions.
- Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).

**BA explanation:** "A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told."

### Acceptance criteria

- Every field except the one under test is valid for the scenario; the other rule named in each finding is fixed.
- A regression check validates the whole request of each negative test except its deliberate field.

**Specification reference (ATL105, word for word):**

- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." ([ATL105 text line 23036](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23036))
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ([ATL105 text line 29405](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29405))
- Appendix E. Valid Card Type Codes, PDF p.521 (printed Appendix E-4): "020 Credit Credit" ([ATL105 text line 28502](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L28502))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "8 Purchase reversal Purchase reversal/void" ([ATL105 text line 29431](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29431))
- Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08, PDF p.575 (printed Appendix I-26): "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." ([ATL105 text line 30662](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30662))
- Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02, PDF p.589 (printed Appendix I-40): "This field is required for all subsequent Credential on File transactions." ([ATL105 text line 31460](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L31460))
- Section 10.13.2.4.2 Stored Credential Use Cases, PDF p.144 (printed 10-65): "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." ([ATL105 text line 6708](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L6708))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "10 Credential on file" ([ATL105 text line 34760](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34760))
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "3 POS Authorization Only Point-of-sale authorization only (no draft capture)" ([ATL105 text line 29411](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29411))
- Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005), PDF p.555 (printed Appendix I-6): "Point-of-Service Entry Mode Information" ([ATL105 text line 29811](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29811))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "02 Magnetic stripe read with partial track data" ([ATL105 text line 34754](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34754))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.639 (printed Appendix J-2): "1 PIN entry capability (including both EMV Contact and Contactless)" ([ATL105 text line 34804](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34804))
- Appendix I. Variable Information Data Layouts - POS Condition Code (Table 030), PDF p.568 (printed Appendix I-19): "Required for all EMV transactions, all internet based transactions (Ex: Mobile Commerce, ecommerce and In App), and all Credential on File transactions." ([ATL105 text line 30379](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30379))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "C Mail/Phone Reversal Mail/Telephone reversal/void" ([ATL105 text line 29437](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29437))

**Test data excerpt - [TC-024267](#tc-024267), step 1, `TD-TC-024267.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
```

<a id="d3"></a>

## Defect 3: Totals Request does not match the transactions of the flow

**Priority:** High · **Kind:** Test data defect · **Test cases:** 2 shown (18 in the run) · **Defect id:** D-01 (also in 27-11 (28 test cases))

<details><summary>All 18 test cases of the run with this defect (click to expand)</summary>

[TC-024396](#tc-024396), [TC-024397](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L192), [TC-024409](#tc-024409), [TC-024410](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L204), [TC-024422](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L215), [TC-024423](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L216), [TC-024435](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L227), [TC-024436](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L228), [TC-024448](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L239), [TC-024449](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L240), [TC-024460](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L251), [TC-024461](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L252), [TC-024471](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L261), [TC-024480](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L269), [TC-024489](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L277), [TC-024498](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L285), [TC-024507](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L293), [TC-024515](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L301)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-024396](#tc-024396) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L191)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-024396.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step1.auth-only.json), [TD-TC-024396.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step2.completion.json), [TD-TC-024396.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step3.totals.json) |
| [TC-024409](#tc-024409) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L203)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-024409.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step1.auth-only.json), [TD-TC-024409.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step2.completion.json), [TD-TC-024409.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-024396 | 3 | [TD-TC-024396.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-024409 | 3 | [TD-TC-024409.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Count 00001, amount 00001500, grand total 00001500

### Why this is a defect

- Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.

**BA explanation:** "The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason."

### Acceptance criteria

- Card bucket count/amount and Grand Total are computed from the approved steps of the flow; an Authorization Only goes to the AO bucket; a bucket with net count 0 is not sent.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." ([ATL105 text line 3729](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3729))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total." ([ATL105 text line 3731](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3731))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" ([ATL105 text line 3719](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3719))
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))

**Test data excerpt - [TC-024396](#tc-024396), step 3, `TD-TC-024396.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d4"></a>

## Defect 4: Negative tests whose premise is not in ATL105 - the expected decline is not justified

**Priority:** High · **Kind:** Test case defect · **Test cases:** 2 shown (3 in the run) · **Defect id:** C-02 (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11))

<details><summary>All 3 test cases of the run with this defect (click to expand)</summary>

[TC-024218](#tc-024218), [TC-024561](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L344), [TC-024577](#tc-024577)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-024577](#tc-024577) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L360)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined | Enhanced Fleet Request (segment 145) omitted where p.561 requires it | [TD-TC-024577.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024577.json) |
| [TC-024218](#tc-024218) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L33)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Acormida (BP PayPoint) Fleet card (transaction not supported) -> declined | [TD-TC-024218.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024218.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-024577 | - | test case record [test_cases.jsonl line 360](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L360) → `test_objective` | `test_objective` = `Enhanced Fleet Request (segment 145) omitted where p.561 requires it`; expected Response Code `1`; `spec_basis[0]` = p.561: "Indicates suspected fraud in an eCommerce or card not present transaction. It is sent only in a purchase reversal transaction request." | The rule this negative test claims to break is not in ATL105 |
| TC-024218 | - | test case record [test_cases.jsonl line 33](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L33) → `test_objective` | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Acormida (BP PayPoint) Fleet card (transaction not supported) -> declined`; expected Response Code `1` | The rule this negative test claims to break is not in ATL105 |

### Expected behavior

- Remove the test or rewrite it around a rule ATL105 states.
- Remove or rewrite the test around a rule ATL105 states.

### Why this is a defect

- PDF p.561 (printed Appendix I-12) does not mention Enhanced Fleet Request at all. The test case's own citation for p.561 (spec_basis, ATL105) reads "Indicates suspected fraud in an eCommerce or card not present transaction. It is sent only in a purchase reversal transaction request." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.
- ATL105 Section 10.1.2 lists Mail/Phone Reversal among the point-of-sale transactions supported for credit card processing.

**BA explanation:** "A negative test must break a rule ATL105 states. These tests send a field ATL105 makes Required whenever its segment is sent (Payment Tender Type in Segment 108, Service Level in Segment 102), call a supported transaction 'not supported' (Mail/Phone Reversal), or leave out a conditional segment that the cited page does not require - and the pages they cite are about something else."

### Acceptance criteria

- Cite the ATL105 rule the test breaks, word for word on the cited page - or remove the test.
- A 'field sent where the spec forbids it' test names the rule that forbids the field; a 'segment omitted' test uses a scenario where ATL105 requires the segment.
- A regression check fails negative tests whose premise is contradicted by Section 11.1 / 12.x.

**Specification reference (ATL105, word for word):**

- Section 11.1 Financial Transactions (Data Section No. 3), PDF p.168 (printed 11-5): "145 Enhanced Fleet Request Segment 999 C Contains data that applies to enhanced fleet offerings." ([ATL105 text line 8009](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L8009))
- Section 10.1.2 Supported Transaction Types, PDF p.83 (printed 10-4): "The following point-of-sale transactions are supported for credit card processing: Purchase/Capture Purchase Reversal Authorization Only Merchandise Return Time-out Reversal Mail/Phone Purchase Mail/Phone Authorization Only Mail/Phone Reversal" ([ATL105 text line 4095](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4095))

**Test data excerpt - [TC-024577](#tc-024577), step 1, `TD-TC-024577.json` (selected fields, actual then expected):**

```jsonc
// actual - line 2
"Financial Transaction Request": {
// expected
"Financial Transaction Request": {  // C-02: no change to the request - what must change is the test (its premise and the expected decline); see the finding
```

<a id="d5"></a>

## Defect 5: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready

**Priority:** High · **Kind:** Awaiting client input / run-time value · **Test cases:** 16 shown (377 in the run) · **Defect id:** I-01 (also in 27-11 (838 test cases))

<details><summary>All 377 test cases of the run with this defect (click to expand)</summary>

[TC-024182](#tc-024182), [TC-024183](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L2), [TC-024184](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L3), [TC-024185](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L4), [TC-024186](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L5), [TC-024187](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L6), [TC-024188](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L7), [TC-024190](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L8), [TC-024191](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L9), [TC-024192](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L10), [TC-024193](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L11), [TC-024195](#tc-024195), [TC-024196](#tc-024196), [TC-024197](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L14), [TC-024198](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L15), [TC-024199](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L16), [TC-024201](#tc-024201), [TC-024202](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L18), [TC-024203](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L19), [TC-024204](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L20), [TC-024205](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L21), [TC-024206](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L22), [TC-024207](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L23), [TC-024208](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L24), [TC-024209](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L25), [TC-024210](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L26), [TC-024211](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L27), [TC-024212](#tc-024212), [TC-024213](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L29), [TC-024214](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L30), [TC-024216](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L31), [TC-024217](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L32), [TC-024218](#tc-024218), [TC-024219](#tc-024219), [TC-024220](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L35), [TC-024221](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L36), [TC-024222](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L37), [TC-024223](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L38), [TC-024224](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L39), [TC-024225](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L40), [TC-024226](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L41), [TC-024227](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L42), [TC-024229](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L43), [TC-024230](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L44), [TC-024231](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L45), [TC-024232](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L46), [TC-024234](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L47), [TC-024235](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L48), [TC-024236](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L49), [TC-024237](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L50), [TC-024238](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L51), [TC-024240](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L52), [TC-024241](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L53), [TC-024242](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L54), [TC-024243](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L55), [TC-024244](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L56), [TC-024245](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L57), [TC-024246](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L58), [TC-024247](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L59), [TC-024248](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L60), [TC-024249](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L61), [TC-024250](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L62), [TC-024251](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L63), [TC-024252](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L64), [TC-024253](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L65), [TC-024255](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L66), [TC-024256](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L67), [TC-024257](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L68), [TC-024258](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L69), [TC-024259](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L70), [TC-024260](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L71), [TC-024262](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L72), [TC-024263](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L73), [TC-024264](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L74), [TC-024265](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L75), [TC-024267](#tc-024267), [TC-024268](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L77), [TC-024269](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L78), [TC-024270](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L79), [TC-024271](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L80), [TC-024273](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L81), [TC-024274](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L82), [TC-024275](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L83), [TC-024276](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L84), [TC-024277](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L85), [TC-024278](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L86), [TC-024279](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L87), [TC-024280](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L88), [TC-024281](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L89), [TC-024282](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L90), [TC-024283](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L91), [TC-024284](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L92), [TC-024285](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L93), [TC-024286](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L94), [TC-024288](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L95), [TC-024289](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L96), [TC-024290](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L97), [TC-024291](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L98), [TC-024292](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L99), [TC-024293](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L100), [TC-024295](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L101), [TC-024296](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L102), [TC-024297](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L103), [TC-024298](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L104), [TC-024300](#tc-024300), [TC-024301](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L106), [TC-024302](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L107), [TC-024303](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L108), [TC-024304](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L109), [TC-024306](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L110), [TC-024307](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L111), [TC-024308](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L112), [TC-024309](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L113), [TC-024310](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L114), [TC-024311](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L115), [TC-024312](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L116), [TC-024313](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L117), [TC-024314](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L118), [TC-024315](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L119), [TC-024316](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L120), [TC-024317](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L121), [TC-024318](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L122), [TC-024319](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L123), [TC-024321](#tc-024321), [TC-024322](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L125), [TC-024323](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L126), [TC-024324](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L127), [TC-024325](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L128), [TC-024326](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L129), [TC-024328](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L130), [TC-024329](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L131), [TC-024330](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L132), [TC-024331](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L133), [TC-024333](#tc-024333), [TC-024334](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L135), [TC-024335](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L136), [TC-024336](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L137), [TC-024337](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L138), [TC-024338](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L139), [TC-024339](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L140), [TC-024340](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L141), [TC-024341](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L142), [TC-024342](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L143), [TC-024343](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L144), [TC-024344](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L145), [TC-024345](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L146), [TC-024346](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L147), [TC-024347](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L148), [TC-024348](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L149), [TC-024349](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L150), [TC-024350](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L151), [TC-024353](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L152), [TC-024354](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L153), [TC-024355](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L154), [TC-024356](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L155), [TC-024357](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L156), [TC-024358](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L157), [TC-024359](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L158), [TC-024361](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L159), [TC-024362](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L160), [TC-024363](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L161), [TC-024364](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L162), [TC-024366](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L163), [TC-024367](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L164), [TC-024368](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L165), [TC-024369](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L166), [TC-024370](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L167), [TC-024372](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L168), [TC-024373](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L169), [TC-024374](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L170), [TC-024375](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L171), [TC-024376](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L172), [TC-024377](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L173), [TC-024378](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L174), [TC-024379](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L175), [TC-024380](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L176), [TC-024381](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L177), [TC-024382](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L178), [TC-024383](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L179), [TC-024384](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L180), [TC-024385](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L181), [TC-024387](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L182), [TC-024388](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L183), [TC-024389](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L184), [TC-024390](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L185), [TC-024391](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L186), [TC-024392](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L187), [TC-024393](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L188), [TC-024394](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L189), [TC-024395](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L190), [TC-024396](#tc-024396), [TC-024397](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L192), [TC-024399](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L193), [TC-024400](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L194), [TC-024401](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L195), [TC-024402](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L196), [TC-024403](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L197), [TC-024404](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L198), [TC-024405](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L199), [TC-024406](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L200), [TC-024407](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L201), [TC-024408](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L202), [TC-024409](#tc-024409), [TC-024410](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L204), [TC-024412](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L205), [TC-024413](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L206), [TC-024414](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L207), [TC-024415](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L208), [TC-024416](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L209), [TC-024417](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L210), [TC-024418](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L211), [TC-024419](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L212), [TC-024420](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L213), [TC-024421](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L214), [TC-024422](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L215), [TC-024423](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L216), [TC-024425](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L217), [TC-024426](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L218), [TC-024427](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L219), [TC-024428](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L220), [TC-024429](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L221), [TC-024430](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L222), [TC-024431](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L223), [TC-024432](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L224), [TC-024433](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L225), [TC-024434](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L226), [TC-024435](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L227), [TC-024436](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L228), [TC-024438](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L229), [TC-024439](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L230), [TC-024440](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L231), [TC-024441](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L232), [TC-024442](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L233), [TC-024443](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L234), [TC-024444](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L235), [TC-024445](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L236), [TC-024446](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L237), [TC-024447](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L238), [TC-024448](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L239), [TC-024449](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L240), [TC-024450](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L241), [TC-024451](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L242), [TC-024452](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L243), [TC-024453](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L244), [TC-024454](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L245), [TC-024455](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L246), [TC-024456](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L247), [TC-024457](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L248), [TC-024458](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L249), [TC-024459](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L250) and 127 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-024267](#tc-024267) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L76)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-024267.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024267.step1.purchase.json), [TD-TC-024267.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024267.step2.reversal.json) |
| [TC-024300](#tc-024300) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L105)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-024300.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024300.step1.purchase.json), [TD-TC-024300.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024300.step2.reversal.json) |
| [TC-024195](#tc-024195) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L12)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-024195.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024195.step1.purchase.json), [TD-TC-024195.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024195.step2.reversal.json) |
| [TC-024333](#tc-024333) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L134)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-024333.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024333.step1.purchase.json), [TD-TC-024333.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024333.step2.reversal.json) |
| [TC-024567](#tc-024567) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L350)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Partial Approval Indicator one byte over its documented maximum length (1) → declined | Partial Approval Indicator one byte over its documented maximum length (1) | [TD-TC-024567.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024567.json) |
| [TC-024577](#tc-024577) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L360)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined | Enhanced Fleet Request (segment 145) omitted where p.561 requires it | [TD-TC-024577.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024577.json) |
| [TC-024396](#tc-024396) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L191)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-024396.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step1.auth-only.json), [TD-TC-024396.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step2.completion.json), [TD-TC-024396.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step3.totals.json) |
| [TC-024409](#tc-024409) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L203)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-024409.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step1.auth-only.json), [TD-TC-024409.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step2.completion.json), [TD-TC-024409.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step3.totals.json) |
| [TC-024218](#tc-024218) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L33)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Acormida (BP PayPoint) Fleet card (transaction not supported) -> declined | [TD-TC-024218.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024218.json) |
| [TC-024182](#tc-024182) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-024182.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024182.step1.purchase.json), [TD-TC-024182.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024182.step2.reversal.json) |
| [TC-024212](#tc-024212) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L28)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-024212.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024212.step1.purchase.json), [TD-TC-024212.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024212.step2.totals.json) |
| [TC-024219](#tc-024219) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L34)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved | Happy path: Cancellation as described on p.85 (support to confirm) | [TD-TC-024219.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024219.json) |
| + 4 more: [TC-024321](#tc-024321), [TC-024196](#tc-024196), [TC-024201](#tc-024201), [TC-024472](#tc-024472) | | | | |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-024267 | - | [TD-TC-024267.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024267.step1.purchase.json#L9), [TD-TC-024267.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024267.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-024300 | - | [TD-TC-024300.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024300.step1.purchase.json#L9), [TD-TC-024300.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024300.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-024195 | - | [TD-TC-024195.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024195.step1.purchase.json#L9), [TD-TC-024195.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024195.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-024333 | - | [TD-TC-024333.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024333.step1.purchase.json#L9), [TD-TC-024333.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024333.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-024567 | - | [TD-TC-024567.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024567.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-024577 | - | [TD-TC-024577.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024577.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-024396 | - | [TD-TC-024396.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step1.auth-only.json#L9), [TD-TC-024396.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-024409 | - | [TD-TC-024409.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step1.auth-only.json#L9), [TD-TC-024409.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-024218 | - | [TD-TC-024218.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024218.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-024182 | - | [TD-TC-024182.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024182.step1.purchase.json#L9), [TD-TC-024182.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024182.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-024212 | - | [TD-TC-024212.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024212.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-024219 | - | [TD-TC-024219.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024219.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-024321 | - | [TD-TC-024321.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024321.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-024196 | - | [TD-TC-024196.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024196.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-024201 | - | [TD-TC-024201.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024201.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-024472 | - | [TD-TC-024472.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024472.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |

### Expected behavior

- Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.

### Why it matters

- The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.

**BA explanation:** "Every request uses a made-up terminal. BUYPASS only accepts terminals it has set up, so these tests cannot run until the real Terminal ID is supplied - and they should not be 'ready' until then."

### Acceptance criteria

- Client / BUYPASS supply the real Terminal Identifier of the merchant's terminal; every step uses it and the Segment 100 length is recalculated.
- A test case with a placeholder terminal has a status other than 'ready'.
- A regression check flags 'ready' test cases whose merchant is a placeholder.

**Specification reference (ATL105, word for word):**

- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "The Terminal Identifier must be assigned by and set up at BUYPASS." ([ATL105 text line 23795](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23795))
- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)." ([ATL105 text line 23816](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23816))
- Appendix D. Valid State Codes, PDF p.515 (printed Appendix D-2): "Oregon OR 41" ([ATL105 text line 28244](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L28244))

**Test data excerpt - [TC-024267](#tc-024267), step 1, `TD-TC-024267.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 7
"SegmentLength": "072",
// expected
"SegmentLength": "072",  // I-01: recalculate: 059 + length of the real Terminal Identifier
// actual - line 9
"TerminalIdentifier": "JX41894821001",
// expected
"TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
```

<a id="d6"></a>

## Defect 6: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)

**Priority:** High · **Kind:** Test data defect · **Test cases:** 8 shown (260 in the run) · **Defect id:** D-11 (also in 27-11 (11 test cases))

<details><summary>All 260 test cases of the run with this defect (click to expand)</summary>

[TC-024182](#tc-024182), [TC-024183](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L2), [TC-024184](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L3), [TC-024185](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L4), [TC-024186](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L5), [TC-024187](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L6), [TC-024188](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L7), [TC-024190](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L8), [TC-024191](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L9), [TC-024192](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L10), [TC-024193](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L11), [TC-024199](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L16), [TC-024201](#tc-024201), [TC-024202](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L18), [TC-024203](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L19), [TC-024204](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L20), [TC-024205](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L21), [TC-024208](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L24), [TC-024209](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L25), [TC-024210](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L26), [TC-024211](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L27), [TC-024212](#tc-024212), [TC-024213](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L29), [TC-024214](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L30), [TC-024216](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L31), [TC-024217](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L32), [TC-024219](#tc-024219), [TC-024221](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L36), [TC-024222](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L37), [TC-024223](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L38), [TC-024224](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L39), [TC-024225](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L40), [TC-024226](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L41), [TC-024227](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L42), [TC-024229](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L43), [TC-024230](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L44), [TC-024231](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L45), [TC-024232](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L46), [TC-024238](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L51), [TC-024240](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L52), [TC-024241](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L53), [TC-024242](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L54), [TC-024243](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L55), [TC-024244](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L56), [TC-024247](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L59), [TC-024248](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L60), [TC-024249](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L61), [TC-024250](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L62), [TC-024251](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L63), [TC-024252](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L64), [TC-024253](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L65), [TC-024255](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L66), [TC-024256](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L67), [TC-024257](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L68), [TC-024258](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L69), [TC-024259](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L70), [TC-024260](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L71), [TC-024262](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L72), [TC-024263](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L73), [TC-024264](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L74), [TC-024265](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L75), [TC-024271](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L80), [TC-024273](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L81), [TC-024274](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L82), [TC-024275](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L83), [TC-024276](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L84), [TC-024277](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L85), [TC-024280](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L88), [TC-024281](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L89), [TC-024282](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L90), [TC-024283](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L91), [TC-024284](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L92), [TC-024285](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L93), [TC-024286](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L94), [TC-024288](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L95), [TC-024289](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L96), [TC-024290](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L97), [TC-024291](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L98), [TC-024292](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L99), [TC-024293](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L100), [TC-024295](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L101), [TC-024296](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L102), [TC-024297](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L103), [TC-024298](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L104), [TC-024304](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L109), [TC-024306](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L110), [TC-024307](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L111), [TC-024308](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L112), [TC-024309](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L113), [TC-024310](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L114), [TC-024313](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L117), [TC-024314](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L118), [TC-024315](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L119), [TC-024316](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L120), [TC-024317](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L121), [TC-024318](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L122), [TC-024319](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L123), [TC-024321](#tc-024321), [TC-024322](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L125), [TC-024323](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L126), [TC-024324](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L127), [TC-024325](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L128), [TC-024326](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L129), [TC-024328](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L130), [TC-024329](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L131), [TC-024330](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L132), [TC-024331](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L133), [TC-024337](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L138), [TC-024338](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L139), [TC-024339](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L140), [TC-024340](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L141), [TC-024341](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L142), [TC-024344](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L145), [TC-024345](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L146), [TC-024346](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L147), [TC-024347](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L148), [TC-024348](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L149), [TC-024349](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L150), [TC-024350](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L151), [TC-024353](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L152), [TC-024354](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L153), [TC-024355](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L154), [TC-024356](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L155), [TC-024357](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L156), [TC-024358](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L157), [TC-024359](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L158), [TC-024361](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L159), [TC-024362](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L160), [TC-024363](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L161), [TC-024364](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L162), [TC-024370](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L167), [TC-024372](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L168), [TC-024373](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L169), [TC-024374](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L170), [TC-024375](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L171), [TC-024376](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L172), [TC-024379](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L175), [TC-024380](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L176), [TC-024381](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L177), [TC-024382](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L178), [TC-024383](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L179), [TC-024384](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L180), [TC-024385](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L181), [TC-024387](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L182), [TC-024388](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L183), [TC-024391](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L186), [TC-024392](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L187), [TC-024393](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L188), [TC-024394](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L189), [TC-024395](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L190), [TC-024396](#tc-024396), [TC-024397](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L192), [TC-024401](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L195), [TC-024404](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L198), [TC-024405](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L199), [TC-024406](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L200), [TC-024407](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L201), [TC-024408](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L202), [TC-024409](#tc-024409), [TC-024410](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L204), [TC-024414](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L207), [TC-024417](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L210), [TC-024418](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L211), [TC-024419](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L212), [TC-024420](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L213), [TC-024421](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L214), [TC-024422](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L215), [TC-024423](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L216), [TC-024427](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L219), [TC-024430](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L222), [TC-024431](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L223), [TC-024432](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L224), [TC-024433](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L225), [TC-024434](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L226), [TC-024435](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L227), [TC-024436](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L228), [TC-024440](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L231), [TC-024443](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L234), [TC-024444](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L235), [TC-024445](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L236), [TC-024446](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L237), [TC-024447](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L238), [TC-024448](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L239), [TC-024449](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L240), [TC-024452](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L243), [TC-024455](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L246), [TC-024456](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L247), [TC-024457](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L248), [TC-024458](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L249), [TC-024459](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L250), [TC-024460](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L251), [TC-024461](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L252), [TC-024465](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L255), [TC-024466](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L256), [TC-024469](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L259), [TC-024471](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L261), [TC-024472](#tc-024472), [TC-024475](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L264), [TC-024478](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L267), [TC-024480](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L269), [TC-024481](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L270), [TC-024484](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L272), [TC-024487](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L275), [TC-024489](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L277), [TC-024490](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L278), [TC-024493](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L280), [TC-024496](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L283), [TC-024498](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L285), [TC-024499](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L286), [TC-024502](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L288), [TC-024505](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L291), [TC-024507](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L293), [TC-024508](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L294), [TC-024510](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L296), [TC-024513](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L299), [TC-024515](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L301), [TC-024516](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L302), [TC-024519](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L304), [TC-024520](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L305), [TC-024521](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L306), [TC-024522](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L307), [TC-024523](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L308), [TC-024524](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L309), [TC-024528](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L312), [TC-024531](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L315), [TC-024534](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L318), [TC-024537](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L321), [TC-024540](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L324), [TC-024541](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L325), [TC-024543](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L327), [TC-024544](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L328), [TC-024546](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L330), [TC-024547](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L331), [TC-024549](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L333), [TC-024550](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L334), [TC-024552](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L336), [TC-024553](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L337), [TC-024555](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L339), [TC-024556](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L340), [TC-024557](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L341), [TC-024558](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L342), [TC-024559](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L343), [TC-024578](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L361), [TC-024579](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L362), [TC-024580](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L363), [TC-024581](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L364), [TC-024582](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L365), [TC-024583](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L366), [TC-024584](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L367), [TC-024585](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L368) and 10 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-024396](#tc-024396) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L191)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-024396.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step1.auth-only.json), [TD-TC-024396.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step2.completion.json), [TD-TC-024396.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step3.totals.json) |
| [TC-024409](#tc-024409) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L203)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-024409.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step1.auth-only.json), [TD-TC-024409.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step2.completion.json), [TD-TC-024409.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step3.totals.json) |
| [TC-024182](#tc-024182) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-024182.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024182.step1.purchase.json), [TD-TC-024182.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024182.step2.reversal.json) |
| [TC-024212](#tc-024212) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L28)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-024212.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024212.step1.purchase.json), [TD-TC-024212.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024212.step2.totals.json) |
| [TC-024219](#tc-024219) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L34)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved | Happy path: Cancellation as described on p.85 (support to confirm) | [TD-TC-024219.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024219.json) |
| [TC-024321](#tc-024321) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L124)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved | Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information | [TD-TC-024321.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024321.json) |
| [TC-024201](#tc-024201) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L17)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved | Decision table: Purchase/Capture with cvm = online_pin | [TD-TC-024201.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024201.json) |
| [TC-024472](#tc-024472) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L262)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-024472.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024472.step1.return.json), [TD-TC-024472.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024472.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-024396 | 1 | [TD-TC-024396.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3001` | Prompt Code is not valid |
| TC-024396 | 2 | [TD-TC-024396.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `0001` | Prompt Code is not valid |
| TC-024396 | 3 | [TD-TC-024396.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | `FL  ` | Card Label (Totals) is not valid |
| TC-024409 | 1 | [TD-TC-024409.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3001` | Prompt Code is not valid |
| TC-024409 | 2 | [TD-TC-024409.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `0001` | Prompt Code is not valid |
| TC-024409 | 3 | [TD-TC-024409.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | `FL  ` | Card Label (Totals) is not valid |
| TC-024182 | 1 | [TD-TC-024182.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024182.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0001` | Prompt Code is not valid |
| TC-024182 | 2 | [TD-TC-024182.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024182.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8001` | Prompt Code is not valid |
| TC-024212 | 1 | [TD-TC-024212.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024212.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0001` | Prompt Code is not valid |
| TC-024212 | 2 | [TD-TC-024212.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024212.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `FL  ` | Card Label (Totals) is not valid |
| TC-024219 | 1 | [TD-TC-024219.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024219.json#L10) → `Standard Message Data Segment → PromptCode` | `S001` | Prompt Code is not valid |
| TC-024219 | 1 | [TD-TC-024219.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024219.json#L23) → `Standard Message Data Segment → ApprovalNumber` | `(empty)` | Approval Number is empty |
| TC-024321 | 1 | [TD-TC-024321.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024321.json#L10) → `Standard Message Data Segment → PromptCode` | `0001` | Prompt Code is not valid |
| TC-024321 | 1 | [TD-TC-024321.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024321.json#L58) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-024201 | 1 | [TD-TC-024201.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024201.json#L10) → `Standard Message Data Segment → PromptCode` | `0001` | Prompt Code is not valid |
| TC-024472 | 1 | [TD-TC-024472.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024472.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | `7001` | Prompt Code is not valid |
| TC-024472 | 2 | [TD-TC-024472.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024472.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `FL  ` | Card Label (Totals) is not valid |

### Expected behavior

- A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '001' = see Appendix E.
- A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
- A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
- A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E.
- A value that meets: Transaction Type 'S' = Cancellation; Card Type '001' = see Appendix E.
- Populate Approval Number.
- Add Table 056 sub-table 09 (MasterCard MIT/CIT category).
- A value that meets: Transaction Type '7' = Merchandise return; Card Type '001' = see Appendix E.

### Why this is a defect

- '3001' has Card Type '001', not 020 (Credit).
- 'FL  ' is not the CC bucket of a MasterCard Credit card.
- The field is empty, but the Approval Number is required on a cancellation.
- Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category).

### Acceptance criteria

- Correct the value as stated in the finding.

**Specification reference (ATL105, word for word):**

- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." ([ATL105 text line 23036](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23036))
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "3 POS Authorization Only Point-of-sale authorization only (no draft capture)" ([ATL105 text line 29411](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29411))
- Appendix E. Valid Card Type Codes, PDF p.521 (printed Appendix E-4): "020 Credit Credit" ([ATL105 text line 28502](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L28502))
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ([ATL105 text line 29405](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29405))
- Element 13 Card Label (Chapter 13), PDF p.372 (printed 13-32): "Fixed length of four alphanumeric characters; left-aligned and space-filled" ([ATL105 text line 21792](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21792))
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "8 Purchase reversal Purchase reversal/void" ([ATL105 text line 29431](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29431))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "S Cancellation Cancels a stored value card, credit Authorization Only transaction, and debit Authorization Only transaction." ([ATL105 text line 29448](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29448))
- Section 10.1.2.2 Authorization Only Reversal Transaction, PDF p.85 (printed 10-6): "Element No. 5 (Approval Number)—present in the original transaction—must be present and identical in the Authorization Only Reversal transaction." ([ATL105 text line 4184](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4184))
- Element 5 Approval Number (Chapter 13), PDF p.368 (printed 13-28): "Fixed length of six alphanumeric characters; space-filled" ([ATL105 text line 21567](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21567))
- Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08, PDF p.575 (printed Appendix I-26): "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." ([ATL105 text line 30662](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30662))
- Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02, PDF p.589 (printed Appendix I-40): "This field is required for all subsequent Credential on File transactions." ([ATL105 text line 31460](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L31460))
- Section 10.13.2.4.2 Stored Credential Use Cases, PDF p.144 (printed 10-65): "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." ([ATL105 text line 6708](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L6708))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "10 Credential on file" ([ATL105 text line 34760](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34760))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "7 Merchandise return Merchandise return/refund" ([ATL105 text line 29430](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29430))

**Test data excerpt - [TC-024396](#tc-024396), step 1, `TD-TC-024396.step1.auth-only.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '001' = see Appendix E.
```

<a id="d7"></a>

## Defect 7: 'Different terminal' negative tests use a terminal BUYPASS does not know

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (26 in the run) · **Defect id:** C-07 (also in 27-11 (49 test cases))

<details><summary>All 26 test cases of the run with this defect (click to expand)</summary>

[TC-024196](#tc-024196), [TC-024198](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L15), [TC-024235](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L48), [TC-024237](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L50), [TC-024268](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L77), [TC-024270](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L79), [TC-024301](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L106), [TC-024303](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L108), [TC-024334](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L135), [TC-024336](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L137), [TC-024367](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L164), [TC-024369](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L166), [TC-024390](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L185), [TC-024403](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L197), [TC-024416](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L209), [TC-024429](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L221), [TC-024442](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L233), [TC-024454](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L245), [TC-024468](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L258), [TC-024477](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L266), [TC-024486](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L274), [TC-024495](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L282), [TC-024504](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L290), [TC-024512](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L298), [TC-024571](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L354), [TC-024572](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L355)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-024196](#tc-024196) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L13)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-024196.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024196.step1.purchase.json), [TD-TC-024196.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024196.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-024196 | 2 | [TD-TC-024196.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024196.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821002` | The 'different terminal' is a generated value not set up at BUYPASS |

### Expected behavior

- Use a second real terminal of the same merchant.

### Why it matters

- Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.

**BA explanation:** "To prove that a follow-on from another device is declined, the other device must be a real terminal of the same merchant. With a made-up terminal the decline only proves that unknown terminals are rejected."

### Acceptance criteria

- The follow-on step uses a second real Terminal Identifier of the same merchant, assigned by BUYPASS.

**Specification reference (ATL105, word for word):**

- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "The Terminal Identifier must be assigned by and set up at BUYPASS." ([ATL105 text line 23795](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23795))
- Section 2.3.1 Time-out by Customer's Host/Controller/POS System, PDF p.40 (printed 2-5): "A TOR must be sent from the same device as the original financial transaction request that resulted in the TOR." ([ATL105 text line 2181](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L2181))

**Test data excerpt - [TC-024196](#tc-024196), step 2, `TD-TC-024196.step2.reversal.json` (selected fields, actual then expected):**

```jsonc
// actual - line 7
"SegmentLength": "078",
// expected
"SegmentLength": "078",  // C-07: recalculate: 065 + length of the real Terminal Identifier
// actual - line 9
"TerminalIdentifier": "JX41894821002",
// expected
"TerminalIdentifier": "<second Terminal Identifier of the same merchant, assigned by BUYPASS>",  // N-01: different from step 1 ('JX41894821001') on purpose - the rule this negative test breaks; keep; C-07: a second real terminal of the same merchant (still different from step 1)
```

<a id="d8"></a>

## Defect 8: Expiry format for stored credentials (entry mode 10) not stated

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 3 shown (50 in the run) · **Defect id:** S-01 (also in 27-11 (95 test cases))

<details><summary>All 50 test cases of the run with this defect (click to expand)</summary>

[TC-024321](#tc-024321), [TC-024322](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L125), [TC-024323](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L126), [TC-024324](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L127), [TC-024325](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L128), [TC-024326](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L129), [TC-024328](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L130), [TC-024329](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L131), [TC-024330](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L132), [TC-024331](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L133), [TC-024333](#tc-024333), [TC-024334](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L135), [TC-024335](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L136), [TC-024336](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L137), [TC-024337](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L138), [TC-024338](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L139), [TC-024339](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L140), [TC-024340](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L141), [TC-024341](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L142), [TC-024342](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L143), [TC-024343](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L144), [TC-024344](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L145), [TC-024345](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L146), [TC-024346](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L147), [TC-024347](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L148), [TC-024348](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L149), [TC-024349](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L150), [TC-024350](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L151), [TC-024353](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L152), [TC-024440](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L231), [TC-024441](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L232), [TC-024442](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L233), [TC-024443](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L234), [TC-024444](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L235), [TC-024445](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L236), [TC-024446](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L237), [TC-024447](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L238), [TC-024448](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L239), [TC-024449](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L240), [TC-024450](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L241), [TC-024451](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L242), [TC-024502](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L288), [TC-024503](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L289), [TC-024504](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L290), [TC-024505](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L291), [TC-024506](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L292), [TC-024507](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L293), [TC-024508](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L294), [TC-024509](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L295), [TC-024577](#tc-024577)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-024333](#tc-024333) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L134)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-024333.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024333.step1.purchase.json), [TD-TC-024333.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024333.step2.reversal.json) |
| [TC-024577](#tc-024577) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L360)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined | Enhanced Fleet Request (segment 145) omitted where p.561 requires it | [TD-TC-024577.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024577.json) |
| [TC-024321](#tc-024321) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L124)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved | Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information | [TD-TC-024321.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024321.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-024333 | - | Card Discretionary Block Data (entry mode 10 steps) | `0829` | Expiry format for stored credentials is not stated |
| TC-024577 | - | Card Discretionary Block Data (entry mode 10 steps) | `0631` | Expiry format for stored credentials is not stated |
| TC-024321 | - | Card Discretionary Block Data (entry mode 10 steps) | `1030` | Expiry format for stored credentials is not stated |

### Expected behavior

- Confirm the expiry format for entry mode 10 with BUYPASS.

### Why it matters

- The stored-credential steps send the expiry as MMYY, the format for manually entered cards. ATL105 also says that card data the merchant stored is sent as Account Number = YYMM. Entry mode 10 uses stored credentials, and the spec does not say which of the two applies.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.372 (printed 13-32): "For a card whose number has been manually entered, the expiration date is in MMYY format" ([ATL105 text line 21761](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21761))
- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." ([ATL105 text line 4564](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4564))

<a id="d9"></a>

## Defect 9: Totals Request device versions are generated placeholders

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 4 shown (36 in the run) · **Defect id:** I-05 (also in 27-11 (74 test cases))

<details><summary>All 36 test cases of the run with this defect (click to expand)</summary>

[TC-024211](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L27), [TC-024212](#tc-024212), [TC-024250](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L62), [TC-024251](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L63), [TC-024283](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L91), [TC-024284](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L92), [TC-024316](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L120), [TC-024317](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L121), [TC-024347](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L148), [TC-024348](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L149), [TC-024382](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L178), [TC-024383](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L179), [TC-024396](#tc-024396), [TC-024397](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L192), [TC-024409](#tc-024409), [TC-024410](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L204), [TC-024422](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L215), [TC-024423](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L216), [TC-024435](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L227), [TC-024436](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L228), [TC-024448](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L239), [TC-024449](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L240), [TC-024460](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L251), [TC-024461](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L252), [TC-024471](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L261), [TC-024472](#tc-024472), [TC-024480](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L269), [TC-024481](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L270), [TC-024489](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L277), [TC-024490](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L278), [TC-024498](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L285), [TC-024499](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L286), [TC-024507](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L293), [TC-024508](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L294), [TC-024515](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L301), [TC-024516](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L302)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-024396](#tc-024396) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L191)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-024396.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step1.auth-only.json), [TD-TC-024396.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step2.completion.json), [TD-TC-024396.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step3.totals.json) |
| [TC-024409](#tc-024409) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L203)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-024409.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step1.auth-only.json), [TD-TC-024409.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step2.completion.json), [TD-TC-024409.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step3.totals.json) |
| [TC-024212](#tc-024212) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L28)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-024212.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024212.step1.purchase.json), [TD-TC-024212.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024212.step2.totals.json) |
| [TC-024472](#tc-024472) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L262)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-024472.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024472.step1.return.json), [TD-TC-024472.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024472.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-024396 | 3 | [TD-TC-024396.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step3.totals.json#L5) → `Totals Data Segment` | `HC5LYQDI, 3NC5IS2L, LIRIL8AJ` | The device version fields of the Totals Request are generated values |
| TC-024409 | 3 | [TD-TC-024409.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step3.totals.json#L5) → `Totals Data Segment` | `PHN4FCDB, 02IE7BV0, GIWR28RV` | The device version fields of the Totals Request are generated values |
| TC-024212 | 2 | [TD-TC-024212.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024212.step2.totals.json#L5) → `Totals Data Segment` | `JPK2BEED, B6N7VFDX, IQ1O0EKG` | The device version fields of the Totals Request are generated values |
| TC-024472 | 2 | [TD-TC-024472.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024472.step2.totals.json#L5) → `Totals Data Segment` | `DWEU5K1O, 1FTK8EOH, 2EI2XUIZ` | The device version fields of the Totals Request are generated values |

### Expected behavior

- Use the versions of the certified device that runs the test.

### Why it matters

- ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.

### Acceptance criteria

- Client to supply the versions of the certified device.

**Specification reference (ATL105, word for word):**

- Element 43 Hardware Version (Chapter 13), PDF p.386 (printed 13-46): "Fixed length of four or eight alphanumeric characters" ([ATL105 text line 22384](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L22384))
- Element 96 Software Version (Chapter 13), PDF p.414 (printed 13-74): "Fixed length of eight alphanumeric characters" ([ATL105 text line 23657](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23657))
- Element 39 Firmware Version (Chapter 13), PDF p.384 (printed 13-44): "Fixed length of eight alphanumeric characters" ([ATL105 text line 22307](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L22307))

**Test data excerpt - [TC-024396](#tc-024396), step 3, `TD-TC-024396.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d10"></a>

## Defect 10: Totals: Authorization Only (AO) bucket after the flow

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 2 shown (6 in the run) · **Defect id:** S-02 (also in 27-11 (10 test cases))

<details><summary>All 6 test cases of the run with this defect (click to expand)</summary>

[TC-024396](#tc-024396), [TC-024409](#tc-024409), [TC-024422](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L215), [TC-024435](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L227), [TC-024448](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L239), [TC-024460](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L251)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-024396](#tc-024396) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L191)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-024396.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step1.auth-only.json), [TD-TC-024396.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step2.completion.json), [TD-TC-024396.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step3.totals.json) |
| [TC-024409](#tc-024409) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L203)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-024409.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step1.auth-only.json), [TD-TC-024409.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step2.completion.json), [TD-TC-024409.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-024396 | 3 | [TD-TC-024396.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step3.totals.json#L5) → `Totals Data Segment` | `FL  ` | The Authorization Only step has no AO bucket in the totals |
| TC-024409 | 3 | [TD-TC-024409.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step3.totals.json#L5) → `Totals Data Segment` | `FL  ` | The Authorization Only step has no AO bucket in the totals |

### Expected behavior

- Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.

### Why it matters

- Section 12.6 lists Preauthorization (AO) as bucket 4, and the grand total leaves the AO bucket out. This flow has an approved Authorization Only, but only the FL bucket is sent. ATL105 says cancellations subtract from the AO bucket; it does not say whether a completed authorization stays in it.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" ([ATL105 text line 3719](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3719))

**Test data excerpt - [TC-024396](#tc-024396), step 3, `TD-TC-024396.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d11"></a>

## Defect 11: Expected Response Code not stated for a step, or several codes accepted

**Priority:** Medium · **Kind:** Test case issue to correct · **Test cases:** 3 shown (114 in the run) · **Defect id:** C-04 (also in 27-11 (299 test cases))

<details><summary>All 114 test cases of the run with this defect (click to expand)</summary>

[TC-024182](#tc-024182), [TC-024204](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L20), [TC-024205](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L21), [TC-024206](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L22), [TC-024208](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L24), [TC-024209](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L25), [TC-024210](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L26), [TC-024211](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L27), [TC-024219](#tc-024219), [TC-024221](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L36), [TC-024243](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L55), [TC-024244](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L56), [TC-024245](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L57), [TC-024247](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L59), [TC-024248](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L60), [TC-024249](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L61), [TC-024250](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L62), [TC-024276](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L84), [TC-024277](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L85), [TC-024278](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L86), [TC-024280](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L88), [TC-024281](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L89), [TC-024282](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L90), [TC-024283](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L91), [TC-024309](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L113), [TC-024310](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L114), [TC-024311](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L115), [TC-024313](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L117), [TC-024314](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L118), [TC-024315](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L119), [TC-024316](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L120), [TC-024340](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L141), [TC-024341](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L142), [TC-024342](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L143), [TC-024344](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L145), [TC-024345](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L146), [TC-024346](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L147), [TC-024347](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L148), [TC-024375](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L171), [TC-024376](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L172), [TC-024377](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L173), [TC-024379](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L175), [TC-024380](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L176), [TC-024381](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L177), [TC-024382](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L178), [TC-024392](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L187), [TC-024393](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L188), [TC-024405](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L199), [TC-024406](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L200), [TC-024418](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L211), [TC-024419](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L212), [TC-024431](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L223), [TC-024432](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L224), [TC-024444](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L235), [TC-024445](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L236), [TC-024456](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L247), [TC-024457](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L248), [TC-024465](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L255), [TC-024466](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L256), [TC-024467](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L257), [TC-024468](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L258), [TC-024469](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L259), [TC-024470](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L260), [TC-024471](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L261), [TC-024472](#tc-024472), [TC-024475](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L264), [TC-024476](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L265), [TC-024477](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L266), [TC-024478](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L267), [TC-024479](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L268), [TC-024480](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L269), [TC-024481](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L270), [TC-024484](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L272), [TC-024485](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L273), [TC-024486](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L274), [TC-024487](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L275), [TC-024488](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L276), [TC-024489](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L277), [TC-024490](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L278), [TC-024493](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L280), [TC-024494](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L281), [TC-024495](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L282), [TC-024496](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L283), [TC-024497](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L284), [TC-024498](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L285), [TC-024499](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L286), [TC-024502](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L288), [TC-024503](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L289), [TC-024504](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L290), [TC-024505](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L291), [TC-024506](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L292), [TC-024507](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L293), [TC-024508](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L294), [TC-024510](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L296), [TC-024511](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L297), [TC-024512](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L298), [TC-024513](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L299), [TC-024514](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L300), [TC-024515](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L301), [TC-024516](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L302), [TC-024526](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L310), [TC-024529](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L313), [TC-024532](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L316), [TC-024535](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L319), [TC-024538](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L322), [TC-024555](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L339), [TC-024556](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L340), [TC-024557](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L341), [TC-024558](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L342), [TC-024559](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L343), [TC-024581](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L364), [TC-024582](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L365), [TC-024590](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L373), [TC-024591](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L374)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-024182](#tc-024182) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-024182.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024182.step1.purchase.json), [TD-TC-024182.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024182.step2.reversal.json) |
| [TC-024219](#tc-024219) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L34)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved | Happy path: Cancellation as described on p.85 (support to confirm) | [TD-TC-024219.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024219.json) |
| [TC-024472](#tc-024472) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L262)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-024472.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024472.step1.return.json), [TD-TC-024472.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024472.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-024182 | - | test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)` | `expected_response.response_code (step 2)` = `null` | The test case accepts several Response Codes instead of one |
| TC-024219 | - | test case record [test_cases.jsonl line 34](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L34) → `expected_response.response_code (step 1)` | `expected_response.response_code (step 1)` = `null` | The test case accepts several Response Codes instead of one |
| TC-024472 | - | test case record [test_cases.jsonl line 262](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L262) → `step 1 expected_response` | `step 1 expected_response` = `null` | The test case does not state the expected Response Code |

### Expected behavior

- State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
- State the expected Response Code for this transaction type (from BUYPASS or a reference run).

### Why it matters

- The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.
- The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the cancellation step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.
- The expected response is left open ('?'), so a run cannot pass or fail on the Response Code. Element 83 has a separate approval code for each kind of transaction.

### Acceptance criteria

- State the expected Response Code (from BUYPASS or a reference run).

**Specification reference (ATL105, word for word):**

- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "0 Approved—Purchase/Capture" ([ATL105 text line 23207](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23207))
- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "2 Approved—Authorization only" ([ATL105 text line 23210](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23210))

<a id="d12"></a>

## Defect 12: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 1 shown (36 in the run) · **Defect id:** I-12 (also in 27-11 (102 test cases))

<details><summary>All 36 test cases of the run with this defect (click to expand)</summary>

[TC-024201](#tc-024201), [TC-024240](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L52), [TC-024273](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L81), [TC-024306](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L110), [TC-024372](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L168), [TC-024399](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L193), [TC-024400](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L194), [TC-024412](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L205), [TC-024413](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L206), [TC-024425](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L217), [TC-024426](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L218), [TC-024438](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L229), [TC-024439](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L230), [TC-024450](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L241), [TC-024451](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L242), [TC-024463](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L253), [TC-024464](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L254), [TC-024474](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L263), [TC-024483](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L271), [TC-024492](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L279), [TC-024501](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L287), [TC-024509](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L295), [TC-024518](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L303), [TC-024527](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L311), [TC-024530](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L314), [TC-024533](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L317), [TC-024536](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L320), [TC-024539](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L323), [TC-024542](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L326), [TC-024545](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L329), [TC-024548](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L332), [TC-024551](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L335), [TC-024554](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L338), [TC-024562](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L345), [TC-024574](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L357), [TC-024575](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L358)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-024201](#tc-024201) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L17)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved | Decision table: Purchase/Capture with cvm = online_pin | [TD-TC-024201.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024201.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-024201 | 1 | [TD-TC-024201.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024201.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `4D92AA51ABFA93EF0BC6AC53B862EDCC34D1` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |

### Expected behavior

- Client to supply the value; recalculate the segment length when it is filled in.

### Why it matters

- Declared stand-in: test_data_meta/TD-TC-024201.meta.json lists EncryptedPINBlockData = '4D92AA51ABFA93EF0BC6AC53B862EDCC34D1' as awaiting_client_value (replaced by DUKPT KSN + PIN block from the client's online-PIN test card and key (p.382)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '4D92AA51ABFA93EF0BC6AC53B862EDCC34D1'.

### Acceptance criteria

- Client to supply the value; recalculate the segment length when it is filled in.

**Test data excerpt - [TC-024201](#tc-024201), step 1, `TD-TC-024201.json` (selected fields, actual then expected):**

```jsonc
// actual - line 16
"EncryptedPINBlockData": "4D92AA51ABFA93EF0BC6AC53B862EDCC34D1",
// expected
"EncryptedPINBlockData": "4D92AA51ABFA93EF0BC6AC53B862EDCC34D1",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d13"></a>

## Defect 13: Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (6 in the run) · **Defect id:** S-06 (also in 27-11 (8 test cases))

<details><summary>All 6 test cases of the run with this defect (click to expand)</summary>

[TC-024472](#tc-024472), [TC-024481](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L270), [TC-024490](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L278), [TC-024499](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L286), [TC-024508](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L294), [TC-024516](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L302)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-024472](#tc-024472) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L262)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-024472.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024472.step1.return.json), [TD-TC-024472.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024472.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-024472 | 2 | [TD-TC-024472.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024472.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

### Why it matters

- Section 9.2: a Merchandise Return increases the count and decreases the dollar amount, so the card bucket nets to count 00001 and amount -$15.00. Card Type Total Amount (Element 15) is a fixed-length unsigned 8-digit amount and ATL105 does not say how a negative net amount is sent; the file sends 00000000.

### Acceptance criteria

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places" ([ATL105 text line 21868](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21868))

**Test data excerpt - [TC-024472](#tc-024472), step 2, `TD-TC-024472.step2.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; S-06: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
```

<a id="d14"></a>

## Defect 14: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Priority:** Low · **Kind:** Citation issue · **Test cases:** 3 shown (35 in the run) · **Defect id:** Q-03 (also in 27-11 (95 test cases))

<details><summary>All 35 test cases of the run with this defect (click to expand)</summary>

[TC-024183](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L2), [TC-024190](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L8), [TC-024199](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L16), [TC-024222](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L37), [TC-024229](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L43), [TC-024238](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L51), [TC-024255](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L66), [TC-024262](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L72), [TC-024271](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L80), [TC-024288](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L95), [TC-024295](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L101), [TC-024304](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L109), [TC-024321](#tc-024321), [TC-024328](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L130), [TC-024337](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L138), [TC-024354](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L153), [TC-024361](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L159), [TC-024370](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L167), [TC-024561](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L344), [TC-024562](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L345), [TC-024563](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L346), [TC-024564](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L347), [TC-024565](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L348), [TC-024566](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L349), [TC-024567](#tc-024567), [TC-024568](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L351), [TC-024569](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L352), [TC-024570](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L353), [TC-024571](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L354), [TC-024572](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L355), [TC-024573](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L356), [TC-024574](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L357), [TC-024575](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L358), [TC-024576](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L359), [TC-024577](#tc-024577)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-024567](#tc-024567) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L350)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Partial Approval Indicator one byte over its documented maximum length (1) → declined | Partial Approval Indicator one byte over its documented maximum length (1) | [TD-TC-024567.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024567.json) |
| [TC-024577](#tc-024577) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L360)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined | Enhanced Fleet Request (segment 145) omitted where p.561 requires it | [TD-TC-024577.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024577.json) |
| [TC-024321](#tc-024321) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L124)) | `pending_sme` | BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved | Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information | [TD-TC-024321.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024321.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-024567 | - | test case record [test_cases.jsonl line 350](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L350) → `spec_basis[1]` | `spec_basis[1]` = `p.440: "Partial Approval Indicator: N max 1"` | The quote cited for p.440 is not word-for-word in ATL105 |
| TC-024577 | - | test case record [test_cases.jsonl line 360](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L360) → `spec_basis[6]` | `spec_basis[6]` = p.297: "Cash Advance Var. Max 9 Maximum dollar amount the host should return for the Limit cash advance limit. Decimal point should be included." | The quote cited for p.297 is not word-for-word in ATL105 |
| TC-024321 | - | test case record [test_cases.jsonl line 124](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L124) → `spec_basis[1]` | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` | The quote cited for p.153 is not word-for-word in ATL105 |

### Expected behavior

- Quote the text exactly as it appears: "This value indicates that the Merchant supports credit/debit/fleet Partial Approval transactions.".
- Quote the text exactly as it appears on the page.

### Why it matters

- The test case quotes "Partial Approval Indicator: N max 1" for p.440. Not word-for-word: all its words are on the cited page, but not in this form.

**BA explanation:** "Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule."

### Acceptance criteria

- Every spec_basis quote is ATL105 text, word for word, on the cited page and about this transaction.

**Specification reference (ATL105, word for word):**

- Element 121 Partial Approval Indicator (Chapter 13), PDF p.440 (printed 13-100): "This value indicates that the Merchant supports credit/debit/fleet Partial Approval transactions." ([ATL105 text line 24861](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L24861))

<a id="not-defects"></a>

## Not defects (shown so they are not raised again)

One row per kind of finding with its first example; each test case section below lists its own.

| Kind | Finding (first example) | Test cases | Actual | Where | Why it is correct |
|---|---|---|---|---|---|
| Information | Join Account Number and expiry with '=' in the wire message | [TC-024267](#tc-024267), [TC-024300](#tc-024300), [TC-024195](#tc-024195), [TC-024333](#tc-024333), [TC-024396](#tc-024396), [TC-024409](#tc-024409), [TC-024218](#tc-024218), [TC-024182](#tc-024182), [TC-024219](#tc-024219), [TC-024196](#tc-024196) | `5532841935541998 / 0229` | [TD-TC-024267.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024267.step2.reversal.json#L14), [TD-TC-024267.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024267.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5532841935541998=0229. No change in the test data. |
| Intended violation of a negative test (correct) | Step 2: same sequence number as the original - check failed | [TC-024267](#tc-024267), [TC-024300](#tc-024300), [TC-024195](#tc-024195), [TC-024333](#tc-024333) | `000002` | [TD-TC-024267.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024267.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `242671`). |
| Intended violation of a negative test (correct) | Partial Approval Indicator is not valid | [TC-024567](#tc-024567) | `00` | [TD-TC-024567.json line 25](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024567.json#L25) → `Standard Message Data Segment → PartialApprovalIndicator` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: '00' = not valid.`). |
| Intended violation of a negative test (correct) | Approval Number is empty | [TC-024218](#tc-024218) | `(empty)` | [TD-TC-024218.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024218.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Approval Number.`). |
| Intended violation of a negative test (correct) | Step 2: same terminal as the original - check failed | [TC-024196](#tc-024196) | `JX41894821002` | [TD-TC-024196.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024196.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `JX41894821001`). |

<a id="test-data"></a>

## Test data - actual and expected, per test case

For each test case: its findings (actual value, where it is, what it should be), the test data as delivered (click to expand) and the expected test data - the same file with every change; each changed line ends with a `//` comment naming the defect id. Values in `<...>` must come from the client, BUYPASS or the previous response.

<a id="tc-024267"></a>

### TC-024267 (BR29_TS3_TC12) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0001` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8001` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 76](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L76) · **Every field against ATL105:** [Result_MD_Folder/TC-024267.md](Result_MD_Folder/TC-024267.md) · **Step-by-step guide:** [TC-024267-Manual-Validation.md](Manual%20Validation/TC-024267-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0001` | [TD-TC-024267.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024267.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8001` | [TD-TC-024267.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024267.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0229` | [TD-TC-024267.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024267.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `2902` - the expiry as YYMM (the original's MMYY `0229` with month and year swapped), as every follow-on transaction sends it. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-024267.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024267.step1.purchase.json#L9), [TD-TC-024267.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024267.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-024267.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024267.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `242671`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5532841935541998 / 0229` | [TD-TC-024267.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024267.step2.reversal.json#L14), [TD-TC-024267.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024267.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5532841935541998=0229. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-024267.step1.purchase.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5532841935541998",
      "CardDiscretionaryBlockData": "0229",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "242671",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "011"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-024267.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // I-01: recalculate: 059 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5532841935541998",
      "CardDiscretionaryBlockData": "0229",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "242671",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "011"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-024267.step2.reversal.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "001"
      },
      "AccountNumber": "5532841935541998",
      "CardDiscretionaryBlockData": "0229",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "0VOJHZ",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "011"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-024267.step2.reversal.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // I-01: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E.
        "TransactionType": "8",
        "CardType": "001"
      },
      "AccountNumber": "5532841935541998",
      "CardDiscretionaryBlockData": "2902",  // INFO: the wire message sends AccountNumber '=' this value: 5532841935541998=0229; D-16: expiry as YYMM - the original's MMYY 0229 with month and year swapped (follow-on transaction, Section 10.1.8.2)
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('242671') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "0VOJHZ",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "011"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<a id="tc-024300"></a>

### TC-024300 (BR29_TS4_TC11) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0001` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8001` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 105](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L105) · **Every field against ATL105:** [Result_MD_Folder/TC-024300.md](Result_MD_Folder/TC-024300.md) · **Step-by-step guide:** [TC-024300-Manual-Validation.md](Manual%20Validation/TC-024300-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0001` | [TD-TC-024300.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024300.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8001` | [TD-TC-024300.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024300.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0130` | [TD-TC-024300.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024300.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `3001` - the expiry as YYMM (the original's MMYY `0130` with month and year swapped), as every follow-on transaction sends it. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-024300.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024300.step1.purchase.json#L9), [TD-TC-024300.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024300.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-024300.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024300.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `243001`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5563478685381424 / 0130` | [TD-TC-024300.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024300.step2.reversal.json#L14), [TD-TC-024300.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024300.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5563478685381424=0130. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-024300.step1.purchase.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5563478685381424",
      "CardDiscretionaryBlockData": "0130",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "243001",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "791"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-024300.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // I-01: recalculate: 059 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5563478685381424",
      "CardDiscretionaryBlockData": "0130",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "243001",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "791"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-024300.step2.reversal.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "001"
      },
      "AccountNumber": "5563478685381424",
      "CardDiscretionaryBlockData": "0130",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "BJK8TC",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "791"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-024300.step2.reversal.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // I-01: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E.
        "TransactionType": "8",
        "CardType": "001"
      },
      "AccountNumber": "5563478685381424",
      "CardDiscretionaryBlockData": "3001",  // INFO: the wire message sends AccountNumber '=' this value: 5563478685381424=0130; D-16: expiry as YYMM - the original's MMYY 0130 with month and year swapped (follow-on transaction, Section 10.1.8.2)
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('243001') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "BJK8TC",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "791"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<a id="tc-024195"></a>

### TC-024195 (BR29_TS1_TC13) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0001` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8001` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 12](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L12) · **Every field against ATL105:** [Result_MD_Folder/TC-024195.md](Result_MD_Folder/TC-024195.md) · **Step-by-step guide:** [TC-024195-Manual-Validation.md](Manual%20Validation/TC-024195-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0001` | [TD-TC-024195.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024195.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8001` | [TD-TC-024195.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024195.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-024195.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024195.step1.purchase.json#L9), [TD-TC-024195.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024195.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-024195.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024195.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `241951`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5567670650610888 / 3107` | [TD-TC-024195.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024195.step2.reversal.json#L14), [TD-TC-024195.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024195.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5567670650610888=3107. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-024195.step1.purchase.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5567670650610888",
      "CardDiscretionaryBlockData": "31071017623693267112",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "241951",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-024195.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5567670650610888",
      "CardDiscretionaryBlockData": "31071017623693267112",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "241951",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-024195.step2.reversal.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "001"
      },
      "AccountNumber": "5567670650610888",
      "CardDiscretionaryBlockData": "3107",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "Y05TU8",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "021"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-024195.step2.reversal.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // I-01: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E.
        "TransactionType": "8",
        "CardType": "001"
      },
      "AccountNumber": "5567670650610888",
      "CardDiscretionaryBlockData": "3107",  // INFO: the wire message sends AccountNumber '=' this value: 5567670650610888=3107
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('241951') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "Y05TU8",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "021"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<a id="tc-024333"></a>

### TC-024333 (BR29_TS5_TC12) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0001` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8001` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 134](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L134) · **Every field against ATL105:** [Result_MD_Folder/TC-024333.md](Result_MD_Folder/TC-024333.md) · **Step-by-step guide:** [TC-024333-Manual-Validation.md](Manual%20Validation/TC-024333-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0001` | [TD-TC-024333.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024333.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-024333.step1.purchase.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024333.step1.purchase.json#L58) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| D-09 | Prompt Code is not valid | Test data defect | `8001` | [TD-TC-024333.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024333.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0829` | [TD-TC-024333.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024333.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `2908` - the expiry as YYMM (the original's MMYY `0829` with month and year swapped), as every follow-on transaction sends it. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-024333.step2.reversal.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024333.step2.reversal.json#L58) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-024333.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024333.step1.purchase.json#L9), [TD-TC-024333.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024333.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0829` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-024333.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024333.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `243331`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560963539828749 / 0829` | [TD-TC-024333.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024333.step2.reversal.json#L14), [TD-TC-024333.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024333.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560963539828749=0829. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-024333.step1.purchase.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5560963539828749",
      "CardDiscretionaryBlockData": "0829",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "243331",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "064",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "101"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100100004"
        },
        {
          "VariableInformationIndicator": "032",
          "VariableInformationLength": "006",
          "VariableInformation": "08001C"
        },
        {
          "VariableInformationIndicator": "049",
          "VariableInformationLength": "004",
          "VariableInformation": "021C"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-024333.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // I-01: recalculate: 059 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5560963539828749",
      "CardDiscretionaryBlockData": "0829",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "243331",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {  // D-09: Add Table 056 sub-table 09 (MasterCard MIT/CIT category).
      "SegmentType": "111",
      "SegmentLength": "064",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "101"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100100004"
        },
        {
          "VariableInformationIndicator": "032",
          "VariableInformationLength": "006",
          "VariableInformation": "08001C"
        },
        {
          "VariableInformationIndicator": "049",
          "VariableInformationLength": "004",
          "VariableInformation": "021C"
        }
      ]
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-024333.step2.reversal.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "001"
      },
      "AccountNumber": "5560963539828749",
      "CardDiscretionaryBlockData": "0829",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "PEIYXR",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "064",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "101"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100100004"
        },
        {
          "VariableInformationIndicator": "032",
          "VariableInformationLength": "006",
          "VariableInformation": "08001C"
        },
        {
          "VariableInformationIndicator": "049",
          "VariableInformationLength": "004",
          "VariableInformation": "021C"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-024333.step2.reversal.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // I-01: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E.
        "TransactionType": "8",
        "CardType": "001"
      },
      "AccountNumber": "5560963539828749",
      "CardDiscretionaryBlockData": "2908",  // INFO: the wire message sends AccountNumber '=' this value: 5560963539828749=0829; D-16: expiry as YYMM - the original's MMYY 0829 with month and year swapped (follow-on transaction, Section 10.1.8.2)
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('243331') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "PEIYXR",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {  // D-09: Add Table 056 sub-table 09 (MasterCard MIT/CIT category).
      "SegmentType": "111",
      "SegmentLength": "064",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "101"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100100004"
        },
        {
          "VariableInformationIndicator": "032",
          "VariableInformationLength": "006",
          "VariableInformation": "08001C"
        },
        {
          "VariableInformationIndicator": "049",
          "VariableInformationLength": "004",
          "VariableInformation": "021C"
        }
      ]
    }
  }
}
```

</details>

<a id="tc-024567"></a>

### TC-024567 (BR29_TS7_TC1) - Partial Approval Indicator one byte over its documented maximum length (1)

**Test name:** BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Partial Approval Indicator one byte over its documented maximum length (1) → declined. **What the test does:** step 1 sends `3001` (POS Authorization Only), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 350](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L350) · **Every field against ATL105:** [Result_MD_Folder/TC-024567.md](Result_MD_Folder/TC-024567.md) · **Step-by-step guide:** [TC-024567-Manual-Validation.md](Manual%20Validation/TC-024567-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `3001` | [TD-TC-024567.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024567.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '001' = see Appendix E. |
| D-09 | Table 005 value is not valid | Test data defect | `021` | [TD-TC-024567.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024567.json#L58) → `Variable Information Data Segment → VariableInformationSection[0]` | 021 |
| Q-03 | The quote cited for p.440 is not word-for-word in ATL105 | Citation issue | `spec_basis[1]` = `p.440: "Partial Approval Indicator: N max 1"` | test case record [test_cases.jsonl line 350](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L350) → `spec_basis[1]` | Quote the text exactly as it appears: "This value indicates that the Merchant supports credit/debit/fleet Partial Approval transactions.". |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-024567.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024567.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Partial Approval Indicator is not valid | Intended violation of a negative test (correct) | `00` | [TD-TC-024567.json line 25](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024567.json#L25) → `Standard Message Data Segment → PartialApprovalIndicator` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: '00' = not valid.`). |

<details><summary>Test data - actual, step 1: TD-TC-024567.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "089",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "001"
      },
      "AccountNumber": "5561360155205816",
      "CardDiscretionaryBlockData": "27051010770284954912",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "245671",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "00"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "021"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-024567.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "089",  // I-01: recalculate: 076 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '001' = see Appendix E.
        "TransactionType": "3",
        "CardType": "001"
      },
      "AccountNumber": "5561360155205816",
      "CardDiscretionaryBlockData": "27051010770284954912",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "245671",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "00"  // N-01: different from step None ('A value that meets: '00' = not valid.') on purpose - the rule this negative test breaks; keep
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "021"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<a id="tc-024577"></a>

### TC-024577 (BR29_TS5_TC1) - Enhanced Fleet Request (segment 145) omitted where p.561 requires it

**Test name:** BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined. **What the test does:** step 1 sends `0001` (POS Purchase/Capture), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 360](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L360) · **Every field against ATL105:** [Result_MD_Folder/TC-024577.md](Result_MD_Folder/TC-024577.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0001` | [TD-TC-024577.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024577.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| D-09 | Table 030 (POS Condition Code) is missing | Test data defect | `tables sent: 005, 031` | [TD-TC-024577.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024577.json#L58) → `Variable Information Data Segment` | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031` | [TD-TC-024577.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024577.json#L58) → `Variable Information Data Segment` | Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| C-02 | The rule this negative test claims to break is not in ATL105 | Test case defect | `test_objective` = `Enhanced Fleet Request (segment 145) omitted where p.561 requires it`; expected Response Code `1`; `spec_basis[0]` = p.561: "Indicates suspected fraud in an eCommerce or card not present transaction. It is sent only in a purchase reversal transaction request." | test case record [test_cases.jsonl line 360](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L360) → `test_objective` | Remove the test or rewrite it around a rule ATL105 states. |
| Q-03 | The quote cited for p.297 is not word-for-word in ATL105 | Citation issue | `spec_basis[6]` = p.297: "Cash Advance Var. Max 9 Maximum dollar amount the host should return for the Limit cash advance limit. Decimal point should be included." | test case record [test_cases.jsonl line 360](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L360) → `spec_basis[6]` | Quote the text exactly as it appears on the page. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-024577.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024577.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0631` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |

<details><summary>Test data - actual, step 1: TD-TC-024577.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5560963227949625",
      "CardDiscretionaryBlockData": "0631",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "245771",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "101"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-024577.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {  // C-02: no change to the request - what must change is the test (its premise and the expected decline); see the finding
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // I-01: recalculate: 059 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5560963227949625",
      "CardDiscretionaryBlockData": "0631",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "245771",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {  // D-09: Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.; D-09: Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-t
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "101"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<a id="tc-024396"></a>

### TC-024396 (BR29_TS7_TC11) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3001` (POS Authorization Only), expected Response Code `2`; step 2 sends `0001` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 191](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L191) · **Every field against ATL105:** [Result_MD_Folder/TC-024396.md](Result_MD_Folder/TC-024396.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `3001` | [TD-TC-024396.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '001' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `0001` | [TD-TC-024396.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `FL  ` | [TD-TC-024396.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-024396.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `HC5LYQDI, 3NC5IS2L, LIRIL8AJ` | [TD-TC-024396.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-024396.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step1.auth-only.json#L9), [TD-TC-024396.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `FL  ` | [TD-TC-024396.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5567209254813059 / 3008` | [TD-TC-024396.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step2.completion.json#L14), [TD-TC-024396.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5567209254813059=3008. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-024396.step1.auth-only.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "001"
      },
      "AccountNumber": "5567209254813059",
      "CardDiscretionaryBlockData": "30081015645985684712",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "243961",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-024396.step1.auth-only.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '001' = see Appendix E.
        "TransactionType": "3",
        "CardType": "001"
      },
      "AccountNumber": "5567209254813059",
      "CardDiscretionaryBlockData": "30081015645985684712",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "243961",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-024396.step2.completion.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5567209254813059",
      "CardDiscretionaryBlockData": "3008",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "243961",
      "ApprovalNumber": "IJ3HV0",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "021"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-024396.step2.completion.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // I-01: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5567209254813059",
      "CardDiscretionaryBlockData": "3008",  // INFO: the wire message sends AccountNumber '=' this value: 5567209254813059=3008
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "243961",
      "ApprovalNumber": "IJ3HV0",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "021"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 3: TD-TC-024396.step3.totals.json (click to expand)</summary>

```json
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "HC5LYQDI",
      "SoftwareVersion": "3NC5IS2L",
      "FirmwareVersion": "LIRIL8AJ",
      "SequenceNumber": "243962",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "FL  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 3: TD-TC-024396.step3.totals.json (changed lines end with //)</summary>

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "HC5LYQDI",
      "SoftwareVersion": "3NC5IS2L",
      "FirmwareVersion": "LIRIL8AJ",
      "SequenceNumber": "243962",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "FL  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<a id="tc-024409"></a>

### TC-024409 (BR29_TS8_TC10) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3001` (POS Authorization Only), expected Response Code `2`; step 2 sends `0001` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 203](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L203) · **Every field against ATL105:** [Result_MD_Folder/TC-024409.md](Result_MD_Folder/TC-024409.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `3001` | [TD-TC-024409.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '001' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `0001` | [TD-TC-024409.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `FL  ` | [TD-TC-024409.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-024409.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `PHN4FCDB, 02IE7BV0, GIWR28RV` | [TD-TC-024409.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-024409.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step1.auth-only.json#L9), [TD-TC-024409.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `FL  ` | [TD-TC-024409.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5569739539869391 / 2907` | [TD-TC-024409.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step2.completion.json#L14), [TD-TC-024409.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5569739539869391=2907. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-024409.step1.auth-only.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "001"
      },
      "AccountNumber": "5569739539869391",
      "CardDiscretionaryBlockData": "29072011651846473612",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "244091",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "911"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-024409.step1.auth-only.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '001' = see Appendix E.
        "TransactionType": "3",
        "CardType": "001"
      },
      "AccountNumber": "5569739539869391",
      "CardDiscretionaryBlockData": "29072011651846473612",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "244091",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "911"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-024409.step2.completion.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5569739539869391",
      "CardDiscretionaryBlockData": "2907",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "244091",
      "ApprovalNumber": "Y8I2QX",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "911"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-024409.step2.completion.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // I-01: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5569739539869391",
      "CardDiscretionaryBlockData": "2907",  // INFO: the wire message sends AccountNumber '=' this value: 5569739539869391=2907
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "244091",
      "ApprovalNumber": "Y8I2QX",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "911"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 3: TD-TC-024409.step3.totals.json (click to expand)</summary>

```json
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "PHN4FCDB",
      "SoftwareVersion": "02IE7BV0",
      "FirmwareVersion": "GIWR28RV",
      "SequenceNumber": "244092",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "FL  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 3: TD-TC-024409.step3.totals.json (changed lines end with //)</summary>

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "PHN4FCDB",
      "SoftwareVersion": "02IE7BV0",
      "FirmwareVersion": "GIWR28RV",
      "SequenceNumber": "244092",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "FL  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<a id="tc-024218"></a>

### TC-024218 (BR29_TS1_TC34) - Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Acormida (BP PayPoint) Fleet card (transaction not supported) -> declined

**Test name:** BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm). **What the test does:** step 1 sends `C001` (Mail/Phone Reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 33](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L33) · **Every field against ATL105:** [Result_MD_Folder/TC-024218.md](Result_MD_Folder/TC-024218.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `C001` | [TD-TC-024218.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024218.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '001' = see Appendix E. |
| C-02 | The rule this negative test claims to break is not in ATL105 | Test case defect | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Acormida (BP PayPoint) Fleet card (transaction not supported) -> declined`; expected Response Code `1` | test case record [test_cases.jsonl line 33](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L33) → `test_objective` | Remove or rewrite the test around a rule ATL105 states. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-024218.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024218.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Approval Number is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-024218.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024218.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Approval Number.`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5569159583220120 / 2903` | [TD-TC-024218.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024218.json#L14), [TD-TC-024218.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024218.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5569159583220120=2903. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-024218.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "C",
        "CardType": "001"
      },
      "AccountNumber": "5569159583220120",
      "CardDiscretionaryBlockData": "2903",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "242181",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "021"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-024218.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {  // C-02: no change to the request - what must change is the test (its premise and the expected decline); see the finding
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // I-01: recalculate: 059 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '001' = see Appendix E.
        "TransactionType": "C",
        "CardType": "001"
      },
      "AccountNumber": "5569159583220120",
      "CardDiscretionaryBlockData": "2903",  // INFO: the wire message sends AccountNumber '=' this value: 5569159583220120=2903
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "242181",
      "ApprovalNumber": "",  // N-01: different from step None ('Populate Approval Number.') on purpose - the rule this negative test breaks; keep
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "021"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<a id="tc-024182"></a>

### TC-024182 (BR29_TS1_TC2) - Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier

**Test name:** BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved. **What the test does:** step 1 sends `0001` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8001` (Purchase reversal), expected Response Code 0/2.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L1) · **Every field against ATL105:** [Result_MD_Folder/TC-024182.md](Result_MD_Folder/TC-024182.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0001` | [TD-TC-024182.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024182.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `8001` | [TD-TC-024182.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024182.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E. |
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 2)` = `null` | test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-024182.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024182.step1.purchase.json#L9), [TD-TC-024182.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024182.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5533443613201349 / 2907` | [TD-TC-024182.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024182.step2.reversal.json#L14), [TD-TC-024182.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024182.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5533443613201349=2907. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-024182.step1.purchase.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5533443613201349",
      "CardDiscretionaryBlockData": "29071010434121606112",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "241821",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "033",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "028",
          "VariableInformationLength": "001",
          "VariableInformation": "Y"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-024182.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5533443613201349",
      "CardDiscretionaryBlockData": "29071010434121606112",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "241821",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "033",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "028",
          "VariableInformationLength": "001",
          "VariableInformation": "Y"
        }
      ]
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-024182.step2.reversal.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "001"
      },
      "AccountNumber": "5533443613201349",
      "CardDiscretionaryBlockData": "2907",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "241821",
      "ApprovalNumber": "I3PD49",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "073",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "021"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "029",
          "VariableInformationLength": "041",
          "VariableInformation": "V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-024182.step2.reversal.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // I-01: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E.
        "TransactionType": "8",
        "CardType": "001"
      },
      "AccountNumber": "5533443613201349",
      "CardDiscretionaryBlockData": "2907",  // INFO: the wire message sends AccountNumber '=' this value: 5533443613201349=2907
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "241821",
      "ApprovalNumber": "I3PD49",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "073",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "021"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "029",
          "VariableInformationLength": "041",
          "VariableInformation": "V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC"
        }
      ]
    }
  }
}
```

</details>

<a id="tc-024212"></a>

### TC-024212 (BR29_TS1_TC29) - Running total / state: Purchase/Capture approved -> Totals Request

**Test name:** BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `0001` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 28](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L28) · **Every field against ATL105:** [Result_MD_Folder/TC-024212.md](Result_MD_Folder/TC-024212.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0001` | [TD-TC-024212.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024212.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `FL  ` | [TD-TC-024212.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024212.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `JPK2BEED, B6N7VFDX, IQ1O0EKG` | [TD-TC-024212.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024212.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-024212.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024212.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |

<details><summary>Test data - actual, step 1: TD-TC-024212.step1.purchase.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5560852696818785",
      "CardDiscretionaryBlockData": "28121017874445952612",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "242121",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-024212.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5560852696818785",
      "CardDiscretionaryBlockData": "28121017874445952612",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "242121",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-024212.step2.totals.json (click to expand)</summary>

```json
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "JPK2BEED",
      "SoftwareVersion": "B6N7VFDX",
      "FirmwareVersion": "IQ1O0EKG",
      "SequenceNumber": "242122",
      "CurrencyCode": "840",
      "GrandTotal": "00001500",
      "CardLabel": "FL  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00001500"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-024212.step2.totals.json (changed lines end with //)</summary>

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "JPK2BEED",
      "SoftwareVersion": "B6N7VFDX",
      "FirmwareVersion": "IQ1O0EKG",
      "SequenceNumber": "242122",
      "CurrencyCode": "840",
      "GrandTotal": "00001500",
      "CardLabel": "FL  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00001500"
    }
  }
}
```

</details>

<a id="tc-024219"></a>

### TC-024219 (BR29_TS1_TC35) - Happy path: Cancellation as described on p.85 (support to confirm)

**Test name:** BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved. **What the test does:** step 1 sends `S001` (Cancellation), expected Response Code 0/2.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 34](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L34) · **Every field against ATL105:** [Result_MD_Folder/TC-024219.md](Result_MD_Folder/TC-024219.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `S001` | [TD-TC-024219.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024219.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'S' = Cancellation; Card Type '001' = see Appendix E. |
| D-11 | Approval Number is empty | Test data defect | `(empty)` | [TD-TC-024219.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024219.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Populate Approval Number. |
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 1)` = `null` | test case record [test_cases.jsonl line 34](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L34) → `expected_response.response_code (step 1)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-024219.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024219.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5563414138580940 / 2911` | [TD-TC-024219.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024219.json#L14), [TD-TC-024219.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024219.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5563414138580940=2911. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-024219.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "S",
        "CardType": "001"
      },
      "AccountNumber": "5563414138580940",
      "CardDiscretionaryBlockData": "2911",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "242191",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "021"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-024219.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // I-01: recalculate: 059 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type 'S' = Cancellation; Card Type '001' = see Appendix E.
        "TransactionType": "S",
        "CardType": "001"
      },
      "AccountNumber": "5563414138580940",
      "CardDiscretionaryBlockData": "2911",  // INFO: the wire message sends AccountNumber '=' this value: 5563414138580940=2911
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "242191",
      "ApprovalNumber": "",  // D-11: Populate Approval Number.
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "021"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<a id="tc-024321"></a>

### TC-024321 (BR29_TS5_TC2) - Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information

**Test name:** BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved. **What the test does:** step 1 sends `0001` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 124](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L124) · **Every field against ATL105:** [Result_MD_Folder/TC-024321.md](Result_MD_Folder/TC-024321.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0001` | [TD-TC-024321.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024321.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| D-11 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-024321.json line 58](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024321.json#L58) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| Q-03 | The quote cited for p.153 is not word-for-word in ATL105 | Citation issue | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` | test case record [test_cases.jsonl line 124](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L124) → `spec_basis[1]` | Quote the text exactly as it appears on the page. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-024321.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024321.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `1030` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |

<details><summary>Test data - actual, step 1: TD-TC-024321.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5569095123792733",
      "CardDiscretionaryBlockData": "1030",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "243211",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "064",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "101"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100100004"
        },
        {
          "VariableInformationIndicator": "032",
          "VariableInformationLength": "006",
          "VariableInformation": "08001C"
        },
        {
          "VariableInformationIndicator": "049",
          "VariableInformationLength": "004",
          "VariableInformation": "021C"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-024321.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // I-01: recalculate: 059 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5569095123792733",
      "CardDiscretionaryBlockData": "1030",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "243211",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {  // D-11: Add Table 056 sub-table 09 (MasterCard MIT/CIT category).
      "SegmentType": "111",
      "SegmentLength": "064",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "101"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100100004"
        },
        {
          "VariableInformationIndicator": "032",
          "VariableInformationLength": "006",
          "VariableInformation": "08001C"
        },
        {
          "VariableInformationIndicator": "049",
          "VariableInformationLength": "004",
          "VariableInformation": "021C"
        }
      ]
    }
  }
}
```

</details>

<a id="tc-024196"></a>

### TC-024196 (BR29_TS1_TC14) - Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined

**Test name:** BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm). **What the test does:** step 1 sends `0001` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8001` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 13](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L13) · **Every field against ATL105:** [Result_MD_Folder/TC-024196.md](Result_MD_Folder/TC-024196.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0001` | [TD-TC-024196.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024196.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8001` | [TD-TC-024196.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024196.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-024196.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024196.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| C-07 | The 'different terminal' is a generated value not set up at BUYPASS | To confirm with BUYPASS / SME | `JX41894821002` | [TD-TC-024196.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024196.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Use a second real terminal of the same merchant. |
| N-01 | Step 2: same terminal as the original - check failed | Intended violation of a negative test (correct) | `JX41894821002` | [TD-TC-024196.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024196.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `JX41894821001`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560992533910708 / 2701` | [TD-TC-024196.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024196.step2.reversal.json#L14), [TD-TC-024196.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024196.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560992533910708=2701. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-024196.step1.purchase.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5560992533910708",
      "CardDiscretionaryBlockData": "27011012143395430012",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "241961",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-024196.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5560992533910708",
      "CardDiscretionaryBlockData": "27011012143395430012",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "241961",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-024196.step2.reversal.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821002",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "001"
      },
      "AccountNumber": "5560992533910708",
      "CardDiscretionaryBlockData": "2701",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "241961",
      "ApprovalNumber": "QVSDDP",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "021"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-024196.step2.reversal.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // C-07: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<second Terminal Identifier of the same merchant, assigned by BUYPASS>",  // N-01: different from step 1 ('JX41894821001') on purpose - the rule this negative test breaks; keep; C-07: a second real terminal of the same merchant (still different from step 1)
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '001' = see Appendix E.
        "TransactionType": "8",
        "CardType": "001"
      },
      "AccountNumber": "5560992533910708",
      "CardDiscretionaryBlockData": "2701",  // INFO: the wire message sends AccountNumber '=' this value: 5560992533910708=2701
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "241961",
      "ApprovalNumber": "QVSDDP",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "021"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<a id="tc-024201"></a>

### TC-024201 (BR29_TS1_TC18) - Decision table: Purchase/Capture with cvm = online_pin

**Test name:** BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved. **What the test does:** step 1 sends `0001` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 17](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L17) · **Every field against ATL105:** [Result_MD_Folder/TC-024201.md](Result_MD_Folder/TC-024201.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0001` | [TD-TC-024201.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024201.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-024201.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024201.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `4D92AA51ABFA93EF0BC6AC53B862EDCC34D1` | [TD-TC-024201.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024201.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-024201.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5532323751474596",
      "CardDiscretionaryBlockData": "32041013332177746312",
      "EncryptedPINBlockData": "4D92AA51ABFA93EF0BC6AC53B862EDCC34D1",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "242011",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-024201.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",  // I-01: recalculate: 111 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "5532323751474596",
      "CardDiscretionaryBlockData": "32041013332177746312",
      "EncryptedPINBlockData": "4D92AA51ABFA93EF0BC6AC53B862EDCC34D1",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "242011",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<a id="tc-024472"></a>

### TC-024472 (BR29_TS13_TC8) - Running total / state: Merchandise Return approved -> Totals Request

**Test name:** BUYPASS ATL105 Acormida (BP PayPoint) Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `7001` (Merchandise return), expected Response Code 0/2; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 262](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L262) · **Every field against ATL105:** [Result_MD_Folder/TC-024472.md](Result_MD_Folder/TC-024472.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `7001` | [TD-TC-024472.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024472.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '7' = Merchandise return; Card Type '001' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `FL  ` | [TD-TC-024472.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024472.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 1 expected_response` = `null` | test case record [test_cases.jsonl line 262](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L262) → `step 1 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `DWEU5K1O, 1FTK8EOH, 2EI2XUIZ` | [TD-TC-024472.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024472.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-024472.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024472.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-06 | The totals do not match the transactions of the flow | To confirm with BUYPASS / SME | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-024472.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024472.step2.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS how a negative net amount is reported in the Totals Request. |

<details><summary>Test data - actual, step 1: TD-TC-024472.step1.return.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "001"
      },
      "AccountNumber": "5560959966505248",
      "CardDiscretionaryBlockData": "31121018233964153612",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "244721",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-024472.step1.return.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '7' = Merchandise return; Card Type '001' = see Appendix E.
        "TransactionType": "7",
        "CardType": "001"
      },
      "AccountNumber": "5560959966505248",
      "CardDiscretionaryBlockData": "31121018233964153612",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "244721",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-024472.step2.totals.json (click to expand)</summary>

```json
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "DWEU5K1O",
      "SoftwareVersion": "1FTK8EOH",
      "FirmwareVersion": "2EI2XUIZ",
      "SequenceNumber": "244722",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "FL  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-024472.step2.totals.json (changed lines end with //)</summary>

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; S-06: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "DWEU5K1O",
      "SoftwareVersion": "1FTK8EOH",
      "FirmwareVersion": "2EI2XUIZ",
      "SequenceNumber": "244722",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "FL  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

## How to demonstrate the defects during the BA discussion

1. **Follow-on steps send the keyed card's expiry as MMYY instead of YYMM** - open [TC-024267](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L76) and read the test name and objective, then open [TD-TC-024267.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024267.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData`: actual `0229`; expected: `CardDiscretionaryBlockData` = `2902` - the expiry as YYMM (the original's MMYY `0229` with month and year swapped), as every follow-on transaction sends it.
2. **Other negative tests that break a second rule besides the one under test** - open [TC-024267](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L76) and read the test name and objective, then open [TD-TC-024267.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024267.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode`: actual `0001`; expected: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.
3. **Totals Request does not match the transactions of the flow** - open [TC-024396](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L191) and read the test name and objective, then open [TD-TC-024396.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step3.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Count 00001, amount 00001500, grand total 00001500
4. **Negative tests whose premise is not in ATL105 - the expected decline is not justified** - open [TC-024577](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L360) and read the test name and objective, then open test case record [test_cases.jsonl line 360](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L360) → `test_objective`: actual `test_objective` = `Enhanced Fleet Request (segment 145) omitted where p.561 requires it`; expected Response Code `1`; `spec_basis[0]` = p.561: "Indicates suspected fraud in an eCommerce or card not present transaction. It is sent only in a purchase reversal transaction request."; expected: Remove the test or rewrite it around a rule ATL105 states.
5. **The Terminal Identifier is a generated placeholder, yet the test cases are marked ready** - open [TC-024267](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L76) and read the test name and objective, then open [TD-TC-024267.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024267.step1.purchase.json#L9), [TD-TC-024267.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024267.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821001`; expected: Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
6. **Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)** - open [TC-024396](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L191) and read the test name and objective, then open [TD-TC-024396.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode`: actual `3001`; expected: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '001' = see Appendix E.
7. **'Different terminal' negative tests use a terminal BUYPASS does not know** - open [TC-024196](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L13) and read the test name and objective, then open [TD-TC-024196.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024196.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821002`; expected: Use a second real terminal of the same merchant.
8. **Expiry format for stored credentials (entry mode 10) not stated** - open [TC-024333](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L134) and read the test name and objective, then open Card Discretionary Block Data (entry mode 10 steps): actual `0829`; expected: Confirm the expiry format for entry mode 10 with BUYPASS.
9. **Totals Request device versions are generated placeholders** - open [TC-024396](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L191) and read the test name and objective, then open [TD-TC-024396.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step3.totals.json#L5) → `Totals Data Segment`: actual `HC5LYQDI, 3NC5IS2L, LIRIL8AJ`; expected: Use the versions of the certified device that runs the test.
10. **Totals: Authorization Only (AO) bucket after the flow** - open [TC-024396](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L191) and read the test name and objective, then open [TD-TC-024396.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step3.totals.json#L5) → `Totals Data Segment`: actual `FL  `; expected: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
11. **Expected Response Code not stated for a step, or several codes accepted** - open [TC-024182](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L1) and read the test name and objective, then open test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)`: actual `expected_response.response_code (step 2)` = `null`; expected: State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
12. **Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)** - open [TC-024201](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L17) and read the test name and objective, then open [TD-TC-024201.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024201.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData`: actual `4D92AA51ABFA93EF0BC6AC53B862EDCC34D1`; expected: Client to supply the value; recalculate the segment length when it is filled in.
13. **Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts** - open [TC-024472](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L262) and read the test name and objective, then open [TD-TC-024472.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024472.step2.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
14. **ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context** - open [TC-024567](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L350) and read the test name and objective, then open test case record [test_cases.jsonl line 350](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl#L350) → `spec_basis[1]`: actual `spec_basis[1]` = `p.440: "Partial Approval Indicator: N max 1"`; expected: Quote the text exactly as it appears: "This value indicates that the Merchant supports credit/debit/fleet Partial Approval transactions.".

## Summary for BA

**14 defects in 16 of the 16 test cases; 6 of them are high priority.**

Raised in the BA defect log:

- Negative tests whose premise is not in ATL105 - the expected decline is not justified - 2 test case(s) (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11)).

Also found by the validator (high priority):

- Follow-on steps send the keyed card's expiry as MMYY instead of YYMM - 3 test case(s) (new in this run (0 test cases in 27-11)).
- Other negative tests that break a second rule besides the one under test - 8 test case(s) (also in 27-11 (3 test cases)).
- Totals Request does not match the transactions of the flow - 2 test case(s) (also in 27-11 (28 test cases)).
- The Terminal Identifier is a generated placeholder, yet the test cases are marked ready - 16 test case(s) (also in 27-11 (838 test cases)).
- Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) - 8 test case(s) (also in 27-11 (11 test cases)).

Medium and low priority: 'Different terminal' negative tests use a terminal BUYPASS does not know (1); Expiry format for stored credentials (entry mode 10) not stated (3); Totals Request device versions are generated placeholders (4); Totals: Authorization Only (AO) bucket after the flow (2); Expected Response Code not stated for a step, or several codes accepted (3); Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (1); Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (1); ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (3).

The risk is misleading test results and coverage, not a demonstrated host defect: the requests must match the scenario each test claims, and nothing can run before the real client values are supplied.

## ATL105 v2026-5 compendium grounding

The validator quotes the ATL105 specification text of release 2026-4 (above). Every defect kind of this sheet is also linked to the rules of the BUYPASS ATL105 v2026-5 Reference Compendium (847 rules, recorded in `knowledge_base/atl105_knowledge.db`). **Basis** = the compendium rule states the requirement the defect checks; **related** = rules to read with the finding; **outside the compendium** = the requirement is in a chapter the compendium does not cover, so the 2026-4 text quoted above is the only basis. Each rule id below was checked against the knowledge base when this sheet was written.

| Defect id | Defect | Test cases in the run | Compendium basis (v2026-5) | Related rules | Outside the compendium |
|---|---|---:|---|---|---|
| D-16 | Follow-on step sends the keyed card's MMYY expiry instead of YYMM | 59 | - | ELEM-A-RULE-036, ELEM-A-RULE-016, ELEM-A-RULE-015 | The card data of a follow-on (reversal, time-out reversal, cancellation, void, completion) as YYMM is stated in ATL105 Chapter 10 (Sections 10.1.8.2 and 10.1.1.2 of release 2026-4), which the compendium does not cover; the validator quotes that text word for word. |
| D-09 | A negative test breaks more than the one rule it is meant to break | 116 | - | VARINFO-RULE-044, ELEM-A-RULE-112, CODE-RULE-033, ELEM-A-RULE-016 | - |
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | 18 | CODE-RULE-052, CODE-RULE-053, SEG-RULE-058, SEG-RULE-059 | SEG-RULE-057 | - |
| C-02 | Negative test premise contradicts ATL105 (the rule it claims to break does not exist) | 3 | - | SEG-RULE-061, SEG-RULE-043 | - |
| I-01 | Terminal Identifier is a generated placeholder | 377 | - | ELEM-A-RULE-111, ELEM-A-RULE-112, SEG-RULE-008 | - |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | 260 | - | SEG-RULE-007, SEG-RULE-012, VARINFO-RULE-013, VARINFO-RULE-044, VARINFO-RULE-098, VARINFO-RULE-059, SEG-RULE-116 | - |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | 26 | - | ELEM-A-RULE-112, CODE-RULE-033, VARINFO-RULE-084 | - |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | 114 | - | ELEM-A-RULE-090, ELEM-A-RULE-091, ELEM-A-RULE-092 | - |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | 36 | - | SEG-RULE-073, SEG-RULE-002 | - |
| I-05 | Totals Request device versions are generated placeholders | 36 | - | SEG-RULE-055, SEG-RULE-056 | - |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | 50 | - | CODE-RULE-024, VARINFO-RULE-060, ELEM-A-RULE-036, ELEM-A-RULE-016 | - |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | 6 | - | CODE-RULE-053, SEG-RULE-058 | - |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | 6 | - | CODE-RULE-052 | - |
| Q-03 | Quote is not word-for-word | 35 | - | - | - |

Basis rules, word for word from the compendium:

- **CODE-RULE-052** (compendium p.292; spec p9-8): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8"
- **CODE-RULE-053** (compendium p.292; spec p9-8): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8"
- **SEG-RULE-058** (compendium p.39; spec p12-20): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)"
- **SEG-RULE-059** (compendium p.39; spec p12-20): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)"

### v2026-5 rule changes that touch this run

Segments sent by the run's requests: 100 (583), 101 (581), 102 (581), 105 (36), 111 (583). Appendix I tables sent in Segment 111: 003 (6), 004 (1), 005 (583), 006 (6), 007 (9), 009 (6), 012 (6), 014 (6), 018 (6), 028 (3), 029 (3), 030 (84), 031 (583), 032 (84), 041 (6), 042 (6), 049 (81), 055 (6), 060 (6), 082 (6).

14 rule(s) of these segments / tables are new or updated in v2026-5 - the AI review checks each one against the test data ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part A):

- **ELEM-B-RULE-140** (compendium p.215; spec p13-159) [new in v2026-5]: "Non-Fuel products in DS 102 (especially MasterCard Enhanced Fleet EMV) 243 identifies the Non-Fuel product measurement code; repeated for up to 10 Non-Fuel products; carried in Variable Information Data Segment (DS 111) Table ID 78, sub-table ID 14 (new v2026-5) p13-159" - about segment 102
- **VARINFO-RULE-188** (compendium p.262; spec pI-81) [new in v2026-5]: "Table 078 → total ≤999; every product code in 078 also present in Product Code Data Segment 102; applicable taxes already included in Standard Segment Transaction Amount (new v2026-5) pI-81" - about segment 102
- **CODE-RULE-063** (compendium p.293; spec pAF-1, pI-88) [new in v2026-5]: "Incremental Auth (App AF): Seg 111 Table 082 Incremental Auth Data (Terminal Transaction Number, unique per terminal for each open IA) should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063). (new v2026-5) pAF-1, pI-88" - about segment 111
- **VARINFO-RULE-195** (compendium p.263; spec pI-87–pI-88) [new in v2026-5]: "Discover Original/Estimated Auth and all subsequent txns (Incremental Auths, partial/full reversals, IA completions) → Table 082 Terminal Transaction Number (length 004) mandatory (new v2026-5) pI-87–pI-88" - about info table I-082
- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [new in v2026-5]: "Table 082 → TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes (new v2026-5) pI-88" - about info table I-082
- **VARINFO-RULE-197** (compendium p.263; spec pI-88) [new in v2026-5]: "Visa/MasterCard/Amex → Table 082 optional (highly encouraged with Table 063); absence not an error (new v2026-5) pI-88" - about info table I-082
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [new in v2026-5]: "Table 032 sub-table 11 → Reserved; not interpreted as Online Refund/Refund Authorization Indicator (new v2026-5) pI-27" - about info table I-032
- **ADDINFO-RULE-046** (compendium p.264; spec pK-26) [updated in v2026-5]: "Visa Fleet EMV 2.0 or MasterCard Enhanced Fleet EMV + I-049/18 = 2/3 + network returns → Table 034 (≤32); I-049/18 = 0/1 or absent → not returned (updated v2026-5) pK-26" - about info table I-049
- **ADDINFO-RULE-051** (compendium p.264; spec pK-31) [updated in v2026-5]: "MasterCard/Maestro + I-049/22 = Y → Table 038 Transaction Link ID (ans, 22, special characters allowed); otherwise absent (updated v2026-5) pK-31" - about info table I-049
- **ADDINFO-RULE-058** (compendium p.265; spec pK-30–pK-31) [new in v2026-5]: "Table 039 returned only when request had I-049/26; Table Length 001; value ∈ {1,2,3} (new v2026-5) pK-30–pK-31" - about info table I-049
- **ADDINFO-RULE-060** (compendium p.265; spec pK-33) [new in v2026-5]: "Table 044 Merchant Tran ID echoed only if I-049/25 = Y; ≤95; Moneris ≤15 (new v2026-5) pK-33" - about info table I-049
- **ADDINFO-RULE-061** (compendium p.265; spec pK-33) [new in v2026-5]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y (new v2026-5) pK-33" - about info table I-049
- **ADDINFO-RULE-062** (compendium p.265; spec pK-33) [new in v2026-5]: "Table 046 Voyager Restriction Code (length 001, N1) returned only if I-049/28 = Y (new v2026-5) pK-33" - about info table I-049
- **ADDINFO-RULE-063** (compendium p.265; spec pK-33–pK-34) [new in v2026-5]: "Table 047 Visa Category Code returned only for card type Visa with I-049/30 in request; length 001; value ∈ {1 Issuer never approves, 2 cannot approve at this time, 3 data quality/revalidate} (new v2026-5) pK-33–pK-34" - about info table I-049

Retired in v2026-5 and never used as a basis: VARINFO-RULE-063, VARINFO-RULE-160 (Online Refund - Table 032 sub-table 11 and Appendix X are Reserved).

## AI review (Copilot) - recorded in the ATL105 knowledge base

<!-- ATL105-KB:AI-REVIEW:BEGIN -->
Run key `acormida_bp_paypoint_fleet:main:20261130-172244-390606` - 31 result(s) recorded by the AI / SME review between 2026-11-30T18:09 and 2026-11-30T18:23: NEEDS_SME 16 · REJECTED 6 · COMPLIANT 5 · CONFIRMED 4. Every rule id and quote was checked against the ATL105 v2026-5 compendium when it was recorded (`add-finding` refuses anything else); corrected results are replaced by their correction.

| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | Rationale | By |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `e0cdbccc` | **NEEDS_SME** | TC-024182 | NONE | Segment 102 -> non-fuel product; Segment 111 -> Table 078 sub-table 14 | `Segment 102 ProductCode=400 UnitofMeasure=U; Table 078 (absent); no Enhanced Fleet segment` | BUYPASS-confirmed whether this request must carry the non-fuel measurement code in Table 078 sub-table 14 | ELEM-B-RULE-140 | medium | Worklist main A1: Opened TD-TC-024182.step1.purchase.json, TD-TC-024182.step2.reversal.json and its sidecar. Segment 102 carries product 400 (General merchandise, a non-fuel product) and no Table 078. The rule says where the non-fuel measurement code is carried, especially for MasterCard Enhanced Fl | copilot |
| 2 | `bb004d93` | **COMPLIANT** | TC-024182 | NONE | Segment 111 -> Table 078 | `(absent); ProductCode=400, ProductCode=400` | Table 078 constraints apply when Table 078 is sent | VARINFO-RULE-188 | high | Worklist main A2: Opened TD-TC-024182.step1.purchase.json, TD-TC-024182.step2.reversal.json and its sidecar; tables sent: 005, 031, 028, 005, 031, 029, not 078. The rule constrains Table 078 when it is sent and does not require inventing it for this request. | copilot |
| 3 | `2d5ad49e` | **COMPLIANT** | TC-024182 | NONE | Segment 111 -> Table 082 | `Table 082 (absent)` | Table 082 on Incremental Authorization transaction types | CODE-RULE-063 | high | Worklist main A3: Opened TD-TC-024182.step1.purchase.json, TD-TC-024182.step2.reversal.json and its sidecar. The test case is a Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier (BR29_TS1_TC2), not an Incremental Authorization s | copilot |
| 4 | `e3993f99` | **COMPLIANT** | TC-024202 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 1594` | Table 082 with a 4-character Terminal Transaction Number | VARINFO-RULE-195 | high | Worklist main A4: Opened TD-TC-024202.json and its sidecar. The 'Decision table: Purchase/Capture with incremental = original' (BR29_TS1_TC19) request sends Table 082 with length 004 (1594, an awaited client value). The mandate is for Discover only; the Acormida (BP PayPoint) Fleet request carries t | copilot |
| 5 | `c5a911b7` | **NEEDS_SME** | TC-024202 | NONE | Segment 111 -> Table 082 | `1594; awaiting_client_value` | Unique TTN per open original IA; retained across its series | VARINFO-RULE-196 | medium | Worklist main A5: Opened TD-TC-024202.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. | copilot |
| 6 | `300fb364` | **COMPLIANT** | TC-024202 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 1594` | Table 082 may be sent; the optionality statement covers Visa / MasterCard / Amex | VARINFO-RULE-197 | high | Worklist main A6: Opened TD-TC-024202.json and its sidecar. The rule makes Table 082 optional for Visa, MasterCard and Amex; the Acormida (BP PayPoint) Fleet request sends it anyway, so its presence cannot break the rule. | copilot |
| 7 | `c45e5efa` | **COMPLIANT** | TC-024221 | NONE | Segment 111 -> Table 032 | `08001I` | Do not send or interpret sub-table 11 as a refund authorization indicator | VARINFO-RULE-167 | high | Worklist main A7: Opened TD-TC-024221.json and its sidecar; Table 032 carries sub-table(s) 08, not the reserved sub-table 11. | copilot |
| 8 | `b3be5834` | **NEEDS_SME** | TC-024321 | NONE | Request I-049/18; response K-034 | `I-049=021C; gating sub-table 18 absent; no captured response` | Check a returned Table 034 against its request gate | ADDINFO-RULE-046 | medium | Worklist main A8: Opened TD-TC-024321.json and its sidecar. The request lacks Table 049 sub-table 18, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 9 | `81c68fac` | **NEEDS_SME** | TC-024321 | NONE | Request I-049/22; response K-038 | `I-049=021C; gating sub-table 22 absent; no captured response` | Check a returned Table 038 against its request gate | ADDINFO-RULE-051 | medium | Worklist main A9: Opened TD-TC-024321.json and its sidecar. The request lacks Table 049 sub-table 22, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 10 | `b0eb5ba8` | **NEEDS_SME** | TC-024321 | NONE | Request I-049/26; response K-039 | `I-049=021C; gating sub-table 26 absent; no captured response` | Check a returned Table 039 against its request gate | ADDINFO-RULE-058 | medium | Worklist main A10: Opened TD-TC-024321.json and its sidecar. The request lacks Table 049 sub-table 26, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 11 | `d49fe4f7` | **NEEDS_SME** | TC-024321 | NONE | Request I-049/25; response K-044 | `I-049=021C; gating sub-table 25 absent; no captured response` | Check a returned Table 044 against its request gate | ADDINFO-RULE-060 | medium | Worklist main A11: Opened TD-TC-024321.json and its sidecar. The request lacks Table 049 sub-table 25, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 12 | `2c07fa7b` | **NEEDS_SME** | TC-024321 | NONE | Request I-049/27; response K-045 | `I-049=021C; gating sub-table 27 absent; no captured response` | Check a returned Table 045 against its request gate | ADDINFO-RULE-061 | medium | Worklist main A12: Opened TD-TC-024321.json and its sidecar. The request lacks Table 049 sub-table 27, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 13 | `62e3f58e` | **NEEDS_SME** | TC-024321 | NONE | Request I-049/28; response K-046 | `I-049=021C; gating sub-table 28 absent; no captured response` | Check a returned Table 046 against its request gate | ADDINFO-RULE-062 | medium | Worklist main A13: Opened TD-TC-024321.json and its sidecar. The request lacks Table 049 sub-table 28, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 14 | `f476d985` | **NEEDS_SME** | TC-024321 | NONE | Request I-049/30; response K-047 | `I-049=021C; gating sub-table 30 absent; no captured response` | Check a returned Table 047 against its request gate | ADDINFO-RULE-063 | medium | Worklist main A14: Opened TD-TC-024321.json and its sidecar. The request lacks Table 049 sub-table 30, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 15 | `205f7087` | **NEEDS_SME** | TC-024267 | D-16 (FIELD_12) | Step 2 Segment 100 -> CardDiscretionaryBlockData | `0229 (step 1 keyed MMYY 0229; Table 005=011)` | BUYPASS-confirmed follow-on card data format for Acormida (BP PayPoint) Fleet (if YYMM as for credit, debit and stored value: 2902) | - | medium | Worklist main C1: Opened TD-TC-024267.step1.purchase.json and TD-TC-024267.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0229) and repeats 0229, which read in the storage format YYMM is month 29 - not a valid month. ATL105 states the YYMM f | copilot |
| 16 | `b3d89735` | **REJECTED** | TC-024195 | D-09 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0001 (card type 001)` | An Appendix E-2b financial card type of the fleet card family (001 is listed as '001 BUYPASS fleet Fleet'); not 020 Credit | - | high | Worklist main C2: Opened TD-TC-024195.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Acormida (BP PayPoint) Fleet test and Appendix E-2b lists 001 as a financial Prompt Code card type of the fleet card family; the 'not 020' finding is a framework fa | copilot |
| 17 | `2815d079` | **CONFIRMED** | TC-024396 | D-01 (TOTALS_FLOW_MISMATCH) | Step 3 Segment 105 -> totals | `FL count 00001, amount 00000000, grand total 00000000` | count 00001, amount 00001500, grand total 00001500 for this flow | CODE-RULE-052 | high | Worklist main C3: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, bu | copilot |
| 18 | `c37cbe64` | **NEEDS_SME** | TC-024218 | C-02 (X_NEG_PREMISE) | Test objective (negative premise) | `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Acormida (BP PayPoint) Fleet card (transaction not supp` | BUYPASS / Petroleum Industry Processing Specifications: is Mail/Phone Reversal supported for Acormida (BP PayPoint) Fleet? | - | medium | Worklist main C4: Opened TD-TC-024218.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of Acormida (BP PayPoint) Fleet, and Section 10.6 sends fleet card processing requirements to a separate document, so ATL105 alone cannot confirm or reject  | copilot |
| 19 | `33e3a89a` | **REJECTED** | TC-024182 | D-11 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0001 (card type 001)` | An Appendix E-2b financial card type of the fleet card family (001 is listed as '001 BUYPASS fleet Fleet'); not 020 Credit | - | high | Worklist main C5: Opened TD-TC-024182.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Acormida (BP PayPoint) Fleet test and Appendix E-2b lists 001 as a financial Prompt Code card type of the fleet card family; the 'not 020' finding is a framework fa | copilot |
| 20 | `7a13cbbb` | **REJECTED** | TC-024196 | C-07 (X_NEG_RANDOM_TERMINAL) | Step 2 Segment 100 -> TerminalIdentifier | `JX41894821002 (step 1 JX41894821001)` | A second terminal assigned and set up by BUYPASS for execution | - | high | Worklist main C6: Opened TD-TC-024196.step1.purchase.json, TD-TC-024196.step2.reversal.json and their sidecars. The different-terminal step deliberately uses a second generated Terminal Identifier (JX41894821002); the recorded BA/dev decision for C-07 classes this generated terminal as an environmen | copilot |
| 21 | `6a9e33a5` | **NEEDS_SME** | TC-024182 | C-04 (EXPECTED_RESPONSE_OPEN) | Expected Response Code | `any of 0, 2` | An operation-specific Response Code oracle | - | medium | Worklist main C7: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-024182.step1.purchase. | copilot |
| 22 | `ea127df1` | **NEEDS_SME** | TC-024321 | S-01 (COF_EXPIRY_FORMAT) | Segment 100 -> CardDiscretionaryBlockData | `1030` | Clarify the expiry format for stored credentials | ELEM-A-RULE-036 | medium | Worklist main C8: Opened TD-TC-024321.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. | copilot |
| 23 | `2c9a54ae` | **NEEDS_SME** | TC-024396 | S-02 (TOTALS_AO_BUCKET) | Segment 105 -> AO bucket | `FL  ` | Clarify the AO bucket treatment after the flow | CODE-RULE-053 | medium | Worklist main C9: Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-024396.step1.aut | copilot |
| 24 | `e9a80a67` | **NEEDS_SME** | TC-024472 | S-06 (TOTALS_NEGATIVE_NET) | Segment 105 -> totals | `count 00001, amount 00000000, grand total 00000000` | BUYPASS-confirmed encoding of a negative amount after the return | CODE-RULE-052 | medium | Worklist main C10: Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-024472.step1.return.json, TD-TC-024472.step2.totals.json. | copilot |
| 25 | `3eb67d88` | **CONFIRMED** | TC-024399 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5168384300953325` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E1: Opened TD-TC-024399.step1.auth-only.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not | copilot |
| 26 | `5b8b0c55` | **CONFIRMED** | TC-024201 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> EncryptedPINBlockData | `4D92AA51ABFA93EF0BC6AC53B862EDCC34D1` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E2: Opened TD-TC-024201.json (line 16) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected. | copilot |
| 27 | `76849a8d` | **NEEDS_SME** | TC-024195 | C-05 | Segment 100 -> PromptCode -> CardType | `0001 (001 BUYPASS fleet Fleet); card type 001 in 581 of 581 test data files with a financial Prompt Code` | The Appendix E-2b card type BUYPASS uses for Acormida (BP PayPoint) Fleet | - | medium | Additional review (not in the worklist): opened TD-TC-024195.step1.purchase.json and counted the card types of the network's test data. This is the Acormida (BP PayPoint) Fleet business requirement (Appendix C authorizer 31 Acormida (BP PayPoint) Fleet), but its requests use the card type that Appen | copilot |
| 28 | `656dcacf` | **REJECTED** | TC-024333 | D-09 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a Acormida (BP PayPoint) Fleet card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P4 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-024333.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the  | copilot |
| 29 | `306ff662` | **CONFIRMED** | TC-024577 | D-09 (TABLE_030_MISSING) | Step 1 Segment 111 -> Table 030 | `tables sent: 005, 031` | Table 030 (10 characters) for the certified terminal | VARINFO-RULE-044 | high | Additional review of easy-read card P6 (TABLE_030_MISSING, not in the worklist): opened TD-TC-024577.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Enhanced Fleet Request (segment 145) omitted where p.561 requires i | copilot |
| 30 | `fe1db486` | **REJECTED** | TC-024321 | D-11 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a Acormida (BP PayPoint) Fleet card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P9 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-024321.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/ | copilot |
| 31 | `faaa43b8` | **REJECTED** | TC-024212 | D-11 (FIELD_105_13) | Step 2 Segment 105 -> CardLabel | `'FL'` | 'FL' (Section 9.2 category of this flow), as sent | - | high | Additional review of easy-read card P10 (FIELD_105_13, not in the worklist): opened TD-TC-024212.step1.purchase.json, TD-TC-024212.step2.totals.json. The totals request (line 20) uses the 'FL' category and fleet card transactions, which Section 9.2 groups under 'FL'. The validator expects the CC buc | copilot |

Quoted compendium text (word for word, with the source it was verified in):

- **ELEM-B-RULE-140** (compendium p.215; spec p13-159) [result 1]: "Non-Fuel products in DS 102 (especially MasterCard Enhanced Fleet EMV) 243 identifies the Non-Fuel product measurement code"
- **VARINFO-RULE-188** (compendium p.262; spec pI-81) [result 2]: "every product code in 078 also present in Product Code Data Segment 102"
- **CODE-RULE-063** (compendium p.293; spec pAF-1, pI-88) [result 3]: "should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063)"
- **VARINFO-RULE-195** (compendium p.263; spec pI-87–pI-88) [result 4]: "Table 082 Terminal Transaction Number (length 004) mandatory"
- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [result 5]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes"
- **VARINFO-RULE-197** (compendium p.263; spec pI-88) [result 6]: "Table 082 optional (highly encouraged with Table 063); absence not an error"
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [result 7]: "Table 032 sub-table 11 → Reserved"
- **ADDINFO-RULE-046** (compendium p.264; spec pK-26) [result 8]: "I-049/18 = 0/1 or absent → not returned"
- **ADDINFO-RULE-051** (compendium p.264; spec pK-31) [result 9]: "MasterCard/Maestro + I-049/22 = Y → Table 038 Transaction Link ID (ans, 22, special characters allowed); otherwise absent"
- **ADDINFO-RULE-058** (compendium p.265; spec pK-30–pK-31) [result 10]: "Table 039 returned only when request had I-049/26"
- **ADDINFO-RULE-060** (compendium p.265; spec pK-33) [result 11]: "Table 044 Merchant Tran ID echoed only if I-049/25 = Y"
- **ADDINFO-RULE-061** (compendium p.265; spec pK-33) [result 12]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y"
- **ADDINFO-RULE-062** (compendium p.265; spec pK-33) [result 13]: "Table 046 Voyager Restriction Code (length 001, N1) returned only if I-049/28 = Y"
- **ADDINFO-RULE-063** (compendium p.265; spec pK-33–pK-34) [result 14]: "Table 047 Visa Category Code returned only for card type Visa with I-049/30 in request"
- **ATL105 2026-3, PDF p.92** [result 15]: "followed by the 4 digit Expiration Date (Storage format – YYMM)"
- **compendium p.274** [result 16]: "001 BUYPASS fleet Fleet"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 17]: "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount"
- **ATL105 2026-3, PDF p.121** [result 18]: "Please refer to the most recent version of the following documents for fleet card processing requirements"
- **compendium p.274** [result 19]: "001 BUYPASS fleet Fleet"
- **ELEM-A-RULE-036** (compendium p.80; spec p13-32) [result 22]: "Manually keyed card → expiration date MMYY in No. 12"
- **CODE-RULE-053** (compendium p.292; spec p9-8) [result 23]: "Grand total excludes AO, SV1, SV3, SV4, HD"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 24]: "Merchandise Return +count/−amount"
- **compendium p.274** [result 27]: "001 BUYPASS fleet Fleet"
- **ATL105 2026-3, PDF p.142** [result 28]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type"
- **VARINFO-RULE-044** (compendium p.258; spec pI-19) [result 29]: "EMV, internet (mCommerce, eCommerce, In-App) or COF txn → Table 030 present, 10 chars"
- **ATL105 2026-3, PDF p.142** [result 30]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type"
- **ATL105 2026-3, PDF p.69** [result 31]: "FL Fleet"
<!-- ATL105-KB:AI-REVIEW:END -->

<a id="appendix"></a>

## Appendix - run files checked, documents and how this sheet was produced

The run's `MANIFEST.json` lists 1,310 files with their SHA-256; 1,310 of them are in the folder. Files these test cases use:

| File | SHA-256 | Same as MANIFEST.json |
|---|---|---|
| [test_cases/test_cases.jsonl](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_cases/test_cases.jsonl) | `0ec413f550aaeaff…` | yes |
| [test_data/TD-TC-024267.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024267.step1.purchase.json) | `985b2c798bf76ad4…` | yes |
| [test_data/TD-TC-024267.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024267.step2.reversal.json) | `74e9e97d5418b98f…` | yes |
| [test_data/TD-TC-024300.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024300.step1.purchase.json) | `4fa9473498bbed39…` | yes |
| [test_data/TD-TC-024300.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024300.step2.reversal.json) | `e5b087afd263d47d…` | yes |
| [test_data/TD-TC-024195.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024195.step1.purchase.json) | `c9d9ec6ba2c699e0…` | yes |
| [test_data/TD-TC-024195.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024195.step2.reversal.json) | `3903a3028e28df66…` | yes |
| [test_data/TD-TC-024333.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024333.step1.purchase.json) | `a80fc03e4a59b601…` | yes |
| [test_data/TD-TC-024333.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024333.step2.reversal.json) | `4a60fe9f27ca83b6…` | yes |
| [test_data/TD-TC-024567.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024567.json) | `1db58bc1a18c6f79…` | yes |
| [test_data/TD-TC-024577.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024577.json) | `8e49e0991557546f…` | yes |
| [test_data/TD-TC-024396.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step1.auth-only.json) | `557a5a0fbda8375d…` | yes |
| [test_data/TD-TC-024396.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step2.completion.json) | `d9ddc3ccf5846498…` | yes |
| [test_data/TD-TC-024396.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024396.step3.totals.json) | `7206a4026ac9f8a6…` | yes |
| [test_data/TD-TC-024409.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step1.auth-only.json) | `d0de4183d2299c86…` | yes |
| [test_data/TD-TC-024409.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step2.completion.json) | `7c0cfbd7b3484213…` | yes |
| [test_data/TD-TC-024409.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024409.step3.totals.json) | `9435246cd769354f…` | yes |
| [test_data/TD-TC-024218.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024218.json) | `1e5c29ad732a65fd…` | yes |
| [test_data/TD-TC-024182.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024182.step1.purchase.json) | `31c7a52a7598c55a…` | yes |
| [test_data/TD-TC-024182.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024182.step2.reversal.json) | `a715048f13e5c99b…` | yes |
| [test_data/TD-TC-024212.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024212.step1.purchase.json) | `fd2c877af73d5ee3…` | yes |
| [test_data/TD-TC-024212.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024212.step2.totals.json) | `6cb8740d232d10c4…` | yes |
| [test_data/TD-TC-024219.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024219.json) | `302709168ada7c10…` | yes |
| [test_data/TD-TC-024321.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024321.json) | `e4fba5a0e5f20432…` | yes |
| [test_data/TD-TC-024196.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024196.step1.purchase.json) | `5384970add12158e…` | yes |
| [test_data/TD-TC-024196.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024196.step2.reversal.json) | `1e0d26c7161b5cb1…` | yes |
| [test_data/TD-TC-024201.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024201.json) | `68c8ec68225eb5a0…` | yes |
| [test_data/TD-TC-024472.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024472.step1.return.json) | `7e099c714e84f212…` | yes |
| [test_data/TD-TC-024472.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/acormida_bp_paypoint_fleet/test_data/TD-TC-024472.step2.totals.json) | `bc20e9b7d15a05ba…` | yes |

The other 591 test data files of the run were read as well, for the checks across test cases (Sequence Number per terminal, identical requests).

| Document | What it is |
|---|---|
| [Result_MD_Folder/ATL105-TD-Validation-Summary.md](Result_MD_Folder/ATL105-TD-Validation-Summary.md) | Summary: every finding with the ATL105 section, PDF page, printed page and exact text, how to check it by hand and the fix |
| [Result_MD_Folder/TC-024267.md](Result_MD_Folder/TC-024267.md) | BR29_TS3_TC12: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-024300.md](Result_MD_Folder/TC-024300.md) | BR29_TS4_TC11: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-024195.md](Result_MD_Folder/TC-024195.md) | BR29_TS1_TC13: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-024333.md](Result_MD_Folder/TC-024333.md) | BR29_TS5_TC12: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-024567.md](Result_MD_Folder/TC-024567.md) | BR29_TS7_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-024577.md](Result_MD_Folder/TC-024577.md) | BR29_TS5_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-024396.md](Result_MD_Folder/TC-024396.md) | BR29_TS7_TC11: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-024409.md](Result_MD_Folder/TC-024409.md) | BR29_TS8_TC10: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-024218.md](Result_MD_Folder/TC-024218.md) | BR29_TS1_TC34: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-024182.md](Result_MD_Folder/TC-024182.md) | BR29_TS1_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-024212.md](Result_MD_Folder/TC-024212.md) | BR29_TS1_TC29: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-024219.md](Result_MD_Folder/TC-024219.md) | BR29_TS1_TC35: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-024321.md](Result_MD_Folder/TC-024321.md) | BR29_TS5_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-024196.md](Result_MD_Folder/TC-024196.md) | BR29_TS1_TC14: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-024201.md](Result_MD_Folder/TC-024201.md) | BR29_TS1_TC18: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-024472.md](Result_MD_Folder/TC-024472.md) | BR29_TS13_TC8: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Manual Validation/TC-024267-Manual-Validation.md](Manual%20Validation/TC-024267-Manual-Validation.md) | BR29_TS3_TC12: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-024300-Manual-Validation.md](Manual%20Validation/TC-024300-Manual-Validation.md) | BR29_TS4_TC11: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-024195-Manual-Validation.md](Manual%20Validation/TC-024195-Manual-Validation.md) | BR29_TS1_TC13: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-024333-Manual-Validation.md](Manual%20Validation/TC-024333-Manual-Validation.md) | BR29_TS5_TC12: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-024567-Manual-Validation.md](Manual%20Validation/TC-024567-Manual-Validation.md) | BR29_TS7_TC1: step-by-step manual validation guide with the ATL105 extracts |

Produced with (from `core-auth-ai-validation-framework/regression-artifact-validator`): `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\acormida_bp_paypoint_fleet --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\acormida_bp_paypoint_fleet" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc`. The validator ran on all 378 test cases of the run; this sheet covers the test cases above.

