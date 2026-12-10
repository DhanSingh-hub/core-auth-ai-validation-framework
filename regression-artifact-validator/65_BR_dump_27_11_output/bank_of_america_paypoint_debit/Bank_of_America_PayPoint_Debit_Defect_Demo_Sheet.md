# Bank of America PayPoint Debit run 65BR-27-11: defect demo sheet for the BA review

> <!-- ATL105-KB:EASY-READ --> **Easier to read:** [Bank_of_America_PayPoint_Debit_Defect_Sheet_Easy_Read.md](Bank_of_America_PayPoint_Debit_Defect_Sheet_Easy_Read.md) lists only the defects, each with one example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 2026-3 PDF page to check it by hand. This sheet keeps the full technical detail.

## Purpose and scope

This sheet validates the AI-generated run `bank_of_america_paypoint_debit` (main run, 253 test cases) with the ATL105 validator and the ATL105 v2026-5 knowledge base. It shows what changed since the previous recorded run, every defect the validator finds with all affected test cases, and the actual and expected test data of representative test cases. Every finding was produced by the ATL105 validator from the test case definitions and their test data files, every ATL105 text quoted here was found word for word on its PDF page, and every compendium rule cited was checked against the knowledge base.

| Item | Value |
|---|---|
| Run | [bank_of_america_paypoint_debit](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/) - MasterCard Credit run of 27 Nov 2026, build `atl105-full-generated-ef2f2fd8b9` (only this run was used; its files were checked against the run's own MANIFEST.json - see the appendix) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf` |
| Test cases | [TC-029390](#tc-029390), [TC-029695](#tc-029695), [TC-029491](#tc-029491), [TC-029530](#tc-029530), [TC-029500](#tc-029500), [TC-029388](#tc-029388), [TC-029404](#tc-029404), [TC-029391](#tc-029391), [TC-029614](#tc-029614) |
| AI result | FAIL 9 |
| Readiness | 9 `pending_sme` |

- **TC** = test case: what the test says it will exercise (`test_cases.jsonl`, one test case per line).
- **TD** = test data: the request prepared for transmission to the host (`test_data/TD-TC-....json`).
- **DS** = data segment (Segment 100, 111, ...); **on the wire** = actually included in the transmitted request.
- **Element** = ATL105 data element (Chapter 13); **Table** = Variable Information table in Segment 111 (Appendix I).
- **FAIL** = must be fixed; **BLOCKED** = cannot run until a client or run-time value is supplied; **REVIEW** = to correct or to confirm with BUYPASS.

These are composition defects in the delivered test cases and test data, found by reading them against ATL105 - not observed production failures. No host transactions were executed for this review.

## What changed since the 27-11 run

The same validator (same ATL105 rules) was run on the 27-11 run (`mastercard_Credit_27_11_24`, 839 test cases, 1,440 test data files: FAIL 34 · BLOCKED 804 · REVIEW 1) and on this run (253 test cases, 453 test data files: FAIL 253), so the counts below can be compared. Both runs are recorded in the ATL105 knowledge base (run keys `mastercard_Credit_27_11_24:main:20261127-171107-62a3bc` and `bank_of_america_paypoint_debit:main:20261130-173021-ccbf35`). A regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.

### Defects the BA logged in earlier runs

| Logged defect | Defect id | What this run does | Status |
|---|---|---|---|
| BA review 19-11-2026 (GST) - Tax Type 1 = GST claimed but not sent (logged on the 16-11 run; still open in the 20-11 run, now on Purchase/Capture) | C-10 | no C-10 for 'Tax Type 1 = GST' in this run | **Not found in this run** - confirm it is fixed |
| BA review 16/19-11-2026 (Table 048 not sent, AI-team register N17-01) - Table 048 MasterCard Authentication Data claimed but not sent; fixed in the 20-11 run (now sent) | C-10 | no C-10 for 'Table 048' in this run | **Not found in this run** - confirm it is fixed |
| BA review 16/19-11-2026 (Table 048) - now sent, scope to confirm - Table 048 is now sent, but on POS purchases; ATL105 applies it to e-commerce 3-D Secure - confirm with BUYPASS | C-12 | no C-12 in this run | **Not found in this run** - confirm it is fixed |
| BA review 19-11-2026 (AVS Table 003 missing) - AVS information expected but no Table 003 sent; fixed in the 20-11 run (Table 003 waits for the client's AVS card data) | C-11 | no C-11 in this run | **Not found in this run** - confirm it is fixed |
| AI-team register N17-03 (Approval Number on an original Authorization Only) - Approval Number sent on an original Authorization Only; fixed in the 20-11 run | D-02 | no D-02 in this run | **Not found in this run** - confirm it is fixed |
| BA review 19-11-2026 (Segment 108) - Negative test premise not in ATL105 (Segment 108 left out although not required, TC-038607); that test is gone in 20-11, the defect type remains | C-02 | 1 test case(s) still have C-02 | **Still open** |
| BA review 19-11-2026 (AVS Table 003 missing) - fixed: Table 003 now waits for client data - AVS tests now carry Table 003 in Segment 111 with the client's AVS data still to supply; the tests are correctly not ready | I-03 | no I-03 for 'Table 003' in this run | **Not found in this run** - confirm it is fixed |

### Every defect kind - 27-11 run against this run (test cases with the finding)

| Id | Defect | Kind | 27-11 (839 TCs) | this run (253 TCs) | Change |
|---|---|---|---:|---:|---|
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | Test data defect | 28 | 12 | fewer |
| D-09 | A negative test breaks more than the one rule it is meant to break | Test data defect | 3 | 74 | more |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | Test data defect | 11 | 179 | more |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | Test data defect | 4 | 0 | **fixed** |
| C-02 | Negative test premise contradicts ATL105 (the rule it claims to break does not exist) | Test case defect | 0 | 1 | **new** |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | Test case issue to correct | 299 | 96 | fewer |
| Q-02 | Quote is on a different page than cited | Citation issue | 1 | 0 | **fixed** |
| Q-03 | Quote is not word-for-word | Citation issue | 44 | 17 | fewer |
| Q-04 | Citation or device checkpoint from an unrelated section or document | Citation issue | 51 | 0 | **fixed** |
| I-01 | Terminal Identifier is a generated placeholder | Awaiting client input / run-time value | 838 | 252 | fewer |
| I-04 | EMV chip data is generated, not from a card / simulator | Awaiting client input / run-time value | 243 | 0 | **fixed** |
| I-05 | Totals Request device versions are generated placeholders | Awaiting client input / run-time value | 74 | 32 | fewer |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | Awaiting client input / run-time value | 102 | 253 | more |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | To confirm with BUYPASS / SME | 49 | 21 | fewer |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | To confirm with BUYPASS / SME | 95 | 0 | **fixed** |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | To confirm with BUYPASS / SME | 10 | 4 | fewer |
| S-05 | Other points to confirm | To confirm with BUYPASS / SME | 86 | 0 | **fixed** |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | To confirm with BUYPASS / SME | 8 | 4 | fewer |

New in this run: **C-02**. Gone: D-13, I-04, Q-02, Q-04, S-01, S-05.

### Declared stand-in values

This run declares its run-time links and client values in `test_data_meta/<file>.meta.json` (`valueSubstitutions`), as its DELIVERY_CONTRACT.md describes: the test data carries a format-valid stand-in and the sidecar names what replaces it. 1,093 findings of checks that only compare the declared stand-in with the test case's placeholder (or with the original step) are reported as I-11 (run-time link) or I-12 (client value) - awaiting values, not defects (decision recorded in the knowledge base); each keeps the validator's own text. The AI review checks one example of each kind ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part E).

| Validator finding | Rule | Declared as | Reported as | Findings |
|---|---|---|---|---:|
| D-06 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 705 |
| D-09 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 388 |

## Defects in this sheet

**In the run** = test cases of the whole run (253) with the defect; **shown** = test cases of this sheet. Each defect section lists every affected test case of the run.

| Defect | In the run | Shown | Kind | Defect id | Priority |
|---|---:|---:|---|---|---|
| [1. Other negative tests that break a second rule besides the one under test](#d1) | 74 | 4 | Test data defect | D-09 (also in 27-11 (3 test cases)) | High |
| [2. Totals Request does not match the transactions of the flow](#d2) | 12 | 2 | Test data defect | D-01 (also in 27-11 (28 test cases)) | High |
| [3. Negative tests whose premise is not in ATL105 - the expected decline is not justified](#d3) | 1 | 1 | Test case defect | C-02 (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11)) | High |
| [4. The Terminal Identifier is a generated placeholder, yet the test cases are marked ready](#d4) | 252 | 9 | Awaiting client input / run-time value | I-01 (also in 27-11 (838 test cases)) | High |
| [5. Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)](#d5) | 179 | 5 | Test data defect | D-11 (also in 27-11 (11 test cases)) | High |
| [6. 'Different terminal' negative tests use a terminal BUYPASS does not know](#d6) | 21 | 1 | To confirm with BUYPASS / SME | C-07 (also in 27-11 (49 test cases)) | Medium |
| [7. Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)](#d7) | 253 | 9 | Awaiting client input / run-time value | I-12 (also in 27-11 (102 test cases)) | Medium |
| [8. Totals Request device versions are generated placeholders](#d8) | 32 | 4 | Awaiting client input / run-time value | I-05 (also in 27-11 (74 test cases)) | Medium |
| [9. Totals: Authorization Only (AO) bucket after the flow](#d9) | 4 | 2 | To confirm with BUYPASS / SME | S-02 (also in 27-11 (10 test cases)) | Medium |
| [10. Expected Response Code not stated for a step, or several codes accepted](#d10) | 96 | 2 | Test case issue to correct | C-04 (also in 27-11 (299 test cases)) | Medium |
| [11. Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts](#d11) | 4 | 1 | To confirm with BUYPASS / SME | S-06 (also in 27-11 (8 test cases)) | Medium |
| [12. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#d12) | 17 | 1 | Citation issue | Q-03 (also in 27-11 (95 test cases)) | Low |

<a id="d1"></a>

## Defect 1: Other negative tests that break a second rule besides the one under test

**Priority:** High · **Kind:** Test data defect · **Test cases:** 4 shown (74 in the run) · **Defect id:** D-09 (also in 27-11 (3 test cases))

<details><summary>All 74 test cases of the run with this defect (click to expand)</summary>

[TC-029390](#tc-029390), [TC-029391](#tc-029391), [TC-029392](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L5), [TC-029393](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L6), [TC-029394](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L7), [TC-029398](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L11), [TC-029399](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L12), [TC-029408](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L19), [TC-029409](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L20), [TC-029410](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L21), [TC-029411](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L22), [TC-029412](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L23), [TC-029416](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L27), [TC-029417](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L28), [TC-029426](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L35), [TC-029427](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L36), [TC-029428](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L37), [TC-029429](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L38), [TC-029430](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L39), [TC-029434](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L43), [TC-029435](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L44), [TC-029444](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L51), [TC-029445](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L52), [TC-029446](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L53), [TC-029447](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L54), [TC-029448](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L55), [TC-029452](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L59), [TC-029453](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L60), [TC-029477](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L78), [TC-029478](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L79), [TC-029479](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L80), [TC-029480](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L81), [TC-029489](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L89), [TC-029493](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L93), [TC-029500](#tc-029500), [TC-029516](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L110), [TC-029517](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L111), [TC-029518](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L112), [TC-029519](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L113), [TC-029528](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L121), [TC-029532](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L125), [TC-029551](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L138), [TC-029552](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L139), [TC-029553](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L140), [TC-029554](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L141), [TC-029563](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L149), [TC-029567](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L153), [TC-029586](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L166), [TC-029587](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L167), [TC-029588](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L168), [TC-029589](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L169), [TC-029598](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L177), [TC-029602](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L181), [TC-029609](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L186), [TC-029610](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L187), [TC-029612](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L189), [TC-029618](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L193), [TC-029619](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L194), [TC-029621](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L196), [TC-029627](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L200), [TC-029628](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L201), [TC-029630](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L203), [TC-029636](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L207), [TC-029637](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L208), [TC-029639](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L210), [TC-029669](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L230), [TC-029671](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L232), [TC-029673](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L234), [TC-029675](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L236), [TC-029694](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L249), [TC-029695](#tc-029695), [TC-029696](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L251), [TC-029698](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L252), [TC-029700](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L253)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-029390](#tc-029390) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L3)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-029390.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step1.purchase.json), [TD-TC-029390.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step2.reversal.json) |
| [TC-029695](#tc-029695) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L250)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Product Code sent empty → declined | Required field Product Code sent empty | [TD-TC-029695.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029695.json) |
| [TC-029500](#tc-029500) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L98)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America PayPoint Debit card (transaction not supported) -> declined | [TD-TC-029500.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029500.json) |
| [TC-029391](#tc-029391) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L4)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-029391.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029391.step1.purchase.json), [TD-TC-029391.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029391.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-029390 | 1 | [TD-TC-029390.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-029390 | 2 | [TD-TC-029390.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8011` | Prompt Code is not valid |
| TC-029695 | 1 | [TD-TC-029695.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029695.json#L10) → `Standard Message Data Segment → PromptCode` | `E011` | Prompt Code is not valid |
| TC-029695 | 1 | [TD-TC-029695.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029695.json#L27) → `Variable Information Data Segment → VariableInformationSection[0]` | `021` | Table 005 value is not valid |
| TC-029500 | 1 | [TD-TC-029500.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029500.json#L10) → `Standard Message Data Segment → PromptCode` | `C011` | Prompt Code is not valid |
| TC-029391 | 1 | [TD-TC-029391.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029391.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-029391 | 2 | [TD-TC-029391.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029391.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8011` | Prompt Code is not valid |

### Expected behavior

- A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.
- A value that meets: Transaction Type '8' = Purchase reversal; Card Type '011' = see Appendix E.
- A value that meets: Transaction Type 'E' = Balance Inquiry; Card Type '011' = see Appendix E.
- 021
- A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '011' = see Appendix E.

### Why this is a defect

- '0011' has Card Type '011', not 020 (Credit).
- '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90).

**BA explanation:** "A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told."

### Acceptance criteria

- Every field except the one under test is valid for the scenario; the other rule named in each finding is fixed.
- A regression check validates the whole request of each negative test except its deliberate field.

**Specification reference (ATL105, word for word):**

- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." ([ATL105 text line 23036](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23036))
- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ([ATL105 text line 29405](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29405))
- Appendix E. Valid Card Type Codes, PDF p.521 (printed Appendix E-4): "020 Credit Credit" ([ATL105 text line 28502](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L28502))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "8 Purchase reversal Purchase reversal/void" ([ATL105 text line 29431](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29431))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "E Balance Inquiry Balance Inquiry—Credit, EBT cash benefits and stored value card" ([ATL105 text line 29440](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29440))
- Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005), PDF p.555 (printed Appendix I-6): "Point-of-Service Entry Mode Information" ([ATL105 text line 29811](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29811))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "02 Magnetic stripe read with partial track data" ([ATL105 text line 34754](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34754))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.639 (printed Appendix J-2): "1 PIN entry capability (including both EMV Contact and Contactless)" ([ATL105 text line 34804](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34804))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "C Mail/Phone Reversal Mail/Telephone reversal/void" ([ATL105 text line 29437](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29437))

**Test data excerpt - [TC-029390](#tc-029390), step 1, `TD-TC-029390.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.
```

<a id="d2"></a>

## Defect 2: Totals Request does not match the transactions of the flow

**Priority:** High · **Kind:** Test data defect · **Test cases:** 2 shown (12 in the run) · **Defect id:** D-01 (also in 27-11 (28 test cases))

<details><summary>All 12 test cases of the run with this defect (click to expand)</summary>

[TC-029491](#tc-029491), [TC-029492](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L92), [TC-029530](#tc-029530), [TC-029531](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L124), [TC-029565](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L151), [TC-029566](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L152), [TC-029600](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L179), [TC-029601](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L180), [TC-029613](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L190), [TC-029622](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L197), [TC-029631](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L204), [TC-029640](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L211)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-029491](#tc-029491) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L91)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-029491.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step1.auth-only.json), [TD-TC-029491.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step2.completion.json), [TD-TC-029491.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step3.totals.json) |
| [TC-029530](#tc-029530) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L123)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-029530.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step1.auth-only.json), [TD-TC-029530.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step2.completion.json), [TD-TC-029530.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-029491 | 3 | [TD-TC-029491.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-029530 | 3 | [TD-TC-029530.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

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

**Test data excerpt - [TC-029491](#tc-029491), step 3, `TD-TC-029491.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d3"></a>

## Defect 3: Negative tests whose premise is not in ATL105 - the expected decline is not justified

**Priority:** High · **Kind:** Test case defect · **Test cases:** 1 shown (1 in the run) · **Defect id:** C-02 (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11))

<details><summary>All 1 test cases of the run with this defect (click to expand)</summary>

[TC-029500](#tc-029500)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-029500](#tc-029500) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L98)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America PayPoint Debit card (transaction not supported) -> declined | [TD-TC-029500.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029500.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-029500 | - | test case record [test_cases.jsonl line 98](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L98) → `test_objective` | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America PayPoint Debit card (transaction not supported) -> declined`; expected Response Code `1` | The rule this negative test claims to break is not in ATL105 |

### Expected behavior

- Remove or rewrite the test around a rule ATL105 states.

### Why this is a defect

- ATL105 Section 10.1.2 lists Mail/Phone Reversal among the point-of-sale transactions supported for credit card processing.

**BA explanation:** "A negative test must break a rule ATL105 states. These tests send a field ATL105 makes Required whenever its segment is sent (Payment Tender Type in Segment 108, Service Level in Segment 102), call a supported transaction 'not supported' (Mail/Phone Reversal), or leave out a conditional segment that the cited page does not require - and the pages they cite are about something else."

### Acceptance criteria

- Cite the ATL105 rule the test breaks, word for word on the cited page - or remove the test.
- A 'field sent where the spec forbids it' test names the rule that forbids the field; a 'segment omitted' test uses a scenario where ATL105 requires the segment.
- A regression check fails negative tests whose premise is contradicted by Section 11.1 / 12.x.

**Specification reference (ATL105, word for word):**

- Section 10.1.2 Supported Transaction Types, PDF p.83 (printed 10-4): "The following point-of-sale transactions are supported for credit card processing: Purchase/Capture Purchase Reversal Authorization Only Merchandise Return Time-out Reversal Mail/Phone Purchase Mail/Phone Authorization Only Mail/Phone Reversal" ([ATL105 text line 4095](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4095))

**Test data excerpt - [TC-029500](#tc-029500), step 1, `TD-TC-029500.json` (selected fields, actual then expected):**

```jsonc
// actual - line 2
"Financial Transaction Request": {
// expected
"Financial Transaction Request": {  // C-02: no change to the request - what must change is the test (its premise and the expected decline); see the finding
```

<a id="d4"></a>

## Defect 4: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready

**Priority:** High · **Kind:** Awaiting client input / run-time value · **Test cases:** 9 shown (252 in the run) · **Defect id:** I-01 (also in 27-11 (838 test cases))

<details><summary>All 252 test cases of the run with this defect (click to expand)</summary>

[TC-029388](#tc-029388), [TC-029389](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L2), [TC-029390](#tc-029390), [TC-029391](#tc-029391), [TC-029392](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L5), [TC-029393](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L6), [TC-029394](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L7), [TC-029395](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L8), [TC-029396](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L9), [TC-029397](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L10), [TC-029398](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L11), [TC-029399](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L12), [TC-029400](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L13), [TC-029401](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L14), [TC-029402](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L15), [TC-029403](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L16), [TC-029404](#tc-029404), [TC-029407](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L18), [TC-029408](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L19), [TC-029409](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L20), [TC-029410](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L21), [TC-029411](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L22), [TC-029412](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L23), [TC-029413](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L24), [TC-029414](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L25), [TC-029415](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L26), [TC-029416](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L27), [TC-029417](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L28), [TC-029418](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L29), [TC-029419](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L30), [TC-029420](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L31), [TC-029421](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L32), [TC-029422](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L33), [TC-029425](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L34), [TC-029426](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L35), [TC-029427](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L36), [TC-029428](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L37), [TC-029429](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L38), [TC-029430](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L39), [TC-029431](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L40), [TC-029432](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L41), [TC-029433](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L42), [TC-029434](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L43), [TC-029435](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L44), [TC-029436](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L45), [TC-029437](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L46), [TC-029438](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L47), [TC-029439](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L48), [TC-029440](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L49), [TC-029443](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L50), [TC-029444](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L51), [TC-029445](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L52), [TC-029446](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L53), [TC-029447](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L54), [TC-029448](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L55), [TC-029449](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L56), [TC-029450](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L57), [TC-029451](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L58), [TC-029452](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L59), [TC-029453](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L60), [TC-029454](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L61), [TC-029455](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L62), [TC-029456](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L63), [TC-029457](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L64), [TC-029458](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L65), [TC-029461](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L66), [TC-029462](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L67), [TC-029463](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L68), [TC-029465](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L69), [TC-029466](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L70), [TC-029467](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L71), [TC-029468](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L72), [TC-029469](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L73), [TC-029471](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L74), [TC-029472](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L75), [TC-029473](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L76), [TC-029474](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L77), [TC-029477](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L78), [TC-029478](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L79), [TC-029479](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L80), [TC-029480](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L81), [TC-029481](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L82), [TC-029483](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L83), [TC-029484](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L84), [TC-029485](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L85), [TC-029486](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L86), [TC-029487](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L87), [TC-029488](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L88), [TC-029489](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L89), [TC-029490](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L90), [TC-029491](#tc-029491), [TC-029492](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L92), [TC-029493](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L93), [TC-029494](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L94), [TC-029495](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L95), [TC-029498](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L96), [TC-029499](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L97), [TC-029500](#tc-029500), [TC-029501](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L99), [TC-029502](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L100), [TC-029504](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L101), [TC-029505](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L102), [TC-029506](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L103), [TC-029507](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L104), [TC-029508](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L105), [TC-029510](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L106), [TC-029511](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L107), [TC-029512](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L108), [TC-029513](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L109), [TC-029516](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L110), [TC-029517](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L111), [TC-029518](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L112), [TC-029519](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L113), [TC-029520](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L114), [TC-029522](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L115), [TC-029523](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L116), [TC-029524](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L117), [TC-029525](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L118), [TC-029526](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L119), [TC-029527](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L120), [TC-029528](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L121), [TC-029529](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L122), [TC-029530](#tc-029530), [TC-029531](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L124), [TC-029532](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L125), [TC-029533](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L126), [TC-029534](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L127), [TC-029537](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L128), [TC-029539](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L129), [TC-029540](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L130), [TC-029541](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L131), [TC-029542](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L132), [TC-029543](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L133), [TC-029545](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L134), [TC-029546](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L135), [TC-029547](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L136), [TC-029548](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L137), [TC-029551](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L138), [TC-029552](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L139), [TC-029553](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L140), [TC-029554](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L141), [TC-029555](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L142), [TC-029557](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L143), [TC-029558](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L144), [TC-029559](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L145), [TC-029560](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L146), [TC-029561](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L147), [TC-029562](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L148), [TC-029563](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L149), [TC-029564](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L150), [TC-029565](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L151), [TC-029566](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L152), [TC-029567](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L153), [TC-029568](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L154), [TC-029569](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L155), [TC-029572](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L156), [TC-029574](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L157), [TC-029575](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L158), [TC-029576](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L159), [TC-029577](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L160), [TC-029578](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L161), [TC-029580](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L162), [TC-029581](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L163), [TC-029582](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L164), [TC-029583](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L165), [TC-029586](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L166), [TC-029587](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L167), [TC-029588](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L168), [TC-029589](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L169), [TC-029590](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L170), [TC-029592](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L171), [TC-029593](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L172), [TC-029594](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L173), [TC-029595](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L174), [TC-029596](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L175), [TC-029597](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L176), [TC-029598](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L177), [TC-029599](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L178), [TC-029600](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L179), [TC-029601](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L180), [TC-029602](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L181), [TC-029603](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L182), [TC-029604](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L183), [TC-029607](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L184), [TC-029608](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L185), [TC-029609](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L186), [TC-029610](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L187), [TC-029611](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L188), [TC-029612](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L189), [TC-029613](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L190), [TC-029614](#tc-029614), [TC-029617](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L192), [TC-029618](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L193), [TC-029619](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L194), [TC-029620](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L195), [TC-029621](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L196), [TC-029622](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L197), [TC-029623](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L198), [TC-029626](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L199), [TC-029627](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L200), [TC-029628](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L201), [TC-029629](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L202), [TC-029630](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L203), [TC-029631](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L204), [TC-029632](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L205), [TC-029635](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L206), [TC-029636](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L207), [TC-029637](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L208), [TC-029638](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L209), [TC-029639](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L210), [TC-029640](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L211), [TC-029641](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L212), [TC-029644](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L213), [TC-029645](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L214), [TC-029648](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L215), [TC-029649](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L216), [TC-029652](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L217), [TC-029653](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L218), [TC-029656](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L219), [TC-029657](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L220), [TC-029660](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L221), [TC-029661](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L222), [TC-029662](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L223), [TC-029663](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L224), [TC-029664](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L225), [TC-029665](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L226), [TC-029666](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L227), [TC-029667](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L228), [TC-029668](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L229), [TC-029669](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L230), [TC-029670](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L231), [TC-029671](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L232), [TC-029672](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L233), [TC-029673](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L234), [TC-029674](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L235), [TC-029675](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L236), [TC-029676](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L237), [TC-029678](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L238), [TC-029680](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L239), [TC-029682](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L240), [TC-029684](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L241), [TC-029685](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L242), [TC-029686](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L243), [TC-029687](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L244), [TC-029688](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L245), [TC-029689](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L246), [TC-029690](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L247), [TC-029691](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L248), [TC-029694](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L249), [TC-029695](#tc-029695) and 2 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-029390](#tc-029390) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L3)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-029390.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step1.purchase.json), [TD-TC-029390.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step2.reversal.json) |
| [TC-029695](#tc-029695) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L250)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Product Code sent empty → declined | Required field Product Code sent empty | [TD-TC-029695.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029695.json) |
| [TC-029491](#tc-029491) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L91)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-029491.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step1.auth-only.json), [TD-TC-029491.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step2.completion.json), [TD-TC-029491.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step3.totals.json) |
| [TC-029530](#tc-029530) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L123)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-029530.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step1.auth-only.json), [TD-TC-029530.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step2.completion.json), [TD-TC-029530.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step3.totals.json) |
| [TC-029500](#tc-029500) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L98)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America PayPoint Debit card (transaction not supported) -> declined | [TD-TC-029500.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029500.json) |
| [TC-029388](#tc-029388) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-029388.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029388.step1.purchase.json), [TD-TC-029388.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029388.step2.reversal.json) |
| [TC-029404](#tc-029404) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L17)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-029404.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029404.step1.purchase.json), [TD-TC-029404.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029404.step2.totals.json) |
| [TC-029391](#tc-029391) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L4)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-029391.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029391.step1.purchase.json), [TD-TC-029391.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029391.step2.reversal.json) |
| [TC-029614](#tc-029614) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L191)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-029614.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029614.step1.return.json), [TD-TC-029614.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029614.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-029390 | - | [TD-TC-029390.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step1.purchase.json#L9), [TD-TC-029390.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-029695 | - | [TD-TC-029695.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029695.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-029491 | - | [TD-TC-029491.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step1.auth-only.json#L9), [TD-TC-029491.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-029530 | - | [TD-TC-029530.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step1.auth-only.json#L9), [TD-TC-029530.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-029500 | - | [TD-TC-029500.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029500.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-029388 | - | [TD-TC-029388.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029388.step1.purchase.json#L9), [TD-TC-029388.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029388.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-029404 | - | [TD-TC-029404.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029404.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-029391 | - | [TD-TC-029391.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029391.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-029614 | - | [TD-TC-029614.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029614.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |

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

**Test data excerpt - [TC-029390](#tc-029390), step 1, `TD-TC-029390.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 7
"SegmentLength": "124",
// expected
"SegmentLength": "124",  // I-01: recalculate: 111 + length of the real Terminal Identifier
// actual - line 9
"TerminalIdentifier": "JX41894821001",
// expected
"TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
```

<a id="d5"></a>

## Defect 5: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)

**Priority:** High · **Kind:** Test data defect · **Test cases:** 5 shown (179 in the run) · **Defect id:** D-11 (also in 27-11 (11 test cases))

<details><summary>All 179 test cases of the run with this defect (click to expand)</summary>

[TC-029388](#tc-029388), [TC-029389](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L2), [TC-029395](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L8), [TC-029396](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L9), [TC-029397](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L10), [TC-029400](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L13), [TC-029401](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L14), [TC-029402](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L15), [TC-029403](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L16), [TC-029404](#tc-029404), [TC-029407](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L18), [TC-029413](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L24), [TC-029414](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L25), [TC-029415](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L26), [TC-029418](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L29), [TC-029419](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L30), [TC-029420](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L31), [TC-029421](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L32), [TC-029422](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L33), [TC-029425](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L34), [TC-029431](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L40), [TC-029432](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L41), [TC-029433](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L42), [TC-029436](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L45), [TC-029437](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L46), [TC-029438](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L47), [TC-029439](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L48), [TC-029440](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L49), [TC-029443](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L50), [TC-029449](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L56), [TC-029450](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L57), [TC-029451](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L58), [TC-029454](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L61), [TC-029455](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L62), [TC-029456](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L63), [TC-029457](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L64), [TC-029458](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L65), [TC-029461](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L66), [TC-029462](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L67), [TC-029463](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L68), [TC-029465](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L69), [TC-029466](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L70), [TC-029467](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L71), [TC-029468](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L72), [TC-029469](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L73), [TC-029471](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L74), [TC-029472](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L75), [TC-029473](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L76), [TC-029474](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L77), [TC-029481](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L82), [TC-029483](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L83), [TC-029484](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L84), [TC-029485](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L85), [TC-029486](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L86), [TC-029487](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L87), [TC-029488](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L88), [TC-029490](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L90), [TC-029491](#tc-029491), [TC-029492](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L92), [TC-029494](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L94), [TC-029495](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L95), [TC-029498](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L96), [TC-029499](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L97), [TC-029501](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L99), [TC-029502](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L100), [TC-029504](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L101), [TC-029505](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L102), [TC-029506](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L103), [TC-029507](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L104), [TC-029508](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L105), [TC-029510](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L106), [TC-029511](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L107), [TC-029512](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L108), [TC-029513](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L109), [TC-029520](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L114), [TC-029522](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L115), [TC-029523](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L116), [TC-029524](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L117), [TC-029525](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L118), [TC-029526](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L119), [TC-029527](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L120), [TC-029529](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L122), [TC-029530](#tc-029530), [TC-029531](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L124), [TC-029533](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L126), [TC-029534](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L127), [TC-029537](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L128), [TC-029539](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L129), [TC-029540](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L130), [TC-029541](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L131), [TC-029542](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L132), [TC-029543](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L133), [TC-029545](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L134), [TC-029546](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L135), [TC-029547](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L136), [TC-029548](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L137), [TC-029555](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L142), [TC-029557](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L143), [TC-029558](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L144), [TC-029559](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L145), [TC-029560](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L146), [TC-029561](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L147), [TC-029562](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L148), [TC-029564](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L150), [TC-029565](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L151), [TC-029566](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L152), [TC-029568](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L154), [TC-029569](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L155), [TC-029572](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L156), [TC-029574](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L157), [TC-029575](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L158), [TC-029576](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L159), [TC-029577](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L160), [TC-029578](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L161), [TC-029580](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L162), [TC-029581](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L163), [TC-029582](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L164), [TC-029583](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L165), [TC-029590](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L170), [TC-029592](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L171), [TC-029593](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L172), [TC-029594](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L173), [TC-029595](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L174), [TC-029596](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L175), [TC-029597](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L176), [TC-029599](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L178), [TC-029600](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L179), [TC-029601](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L180), [TC-029603](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L182), [TC-029604](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L183), [TC-029607](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L184), [TC-029608](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L185), [TC-029611](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L188), [TC-029613](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L190), [TC-029614](#tc-029614), [TC-029617](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L192), [TC-029620](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L195), [TC-029622](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L197), [TC-029623](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L198), [TC-029626](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L199), [TC-029629](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L202), [TC-029631](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L204), [TC-029632](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L205), [TC-029635](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L206), [TC-029638](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L209), [TC-029640](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L211), [TC-029641](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L212), [TC-029644](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L213), [TC-029645](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L214), [TC-029648](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L215), [TC-029649](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L216), [TC-029652](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L217), [TC-029653](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L218), [TC-029656](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L219), [TC-029657](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L220), [TC-029660](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L221), [TC-029661](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L222), [TC-029662](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L223), [TC-029663](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L224), [TC-029664](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L225), [TC-029665](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L226), [TC-029666](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L227), [TC-029667](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L228), [TC-029668](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L229), [TC-029670](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L231), [TC-029672](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L233), [TC-029674](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L235), [TC-029676](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L237), [TC-029678](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L238), [TC-029680](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L239), [TC-029682](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L240), [TC-029684](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L241), [TC-029685](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L242), [TC-029686](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L243), [TC-029687](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L244), [TC-029688](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L245), [TC-029689](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L246), [TC-029690](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L247), [TC-029691](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L248)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-029491](#tc-029491) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L91)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-029491.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step1.auth-only.json), [TD-TC-029491.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step2.completion.json), [TD-TC-029491.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step3.totals.json) |
| [TC-029530](#tc-029530) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L123)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-029530.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step1.auth-only.json), [TD-TC-029530.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step2.completion.json), [TD-TC-029530.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step3.totals.json) |
| [TC-029388](#tc-029388) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-029388.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029388.step1.purchase.json), [TD-TC-029388.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029388.step2.reversal.json) |
| [TC-029404](#tc-029404) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L17)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-029404.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029404.step1.purchase.json), [TD-TC-029404.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029404.step2.totals.json) |
| [TC-029614](#tc-029614) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L191)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-029614.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029614.step1.return.json), [TD-TC-029614.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029614.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-029491 | 1 | [TD-TC-029491.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3011` | Prompt Code is not valid |
| TC-029491 | 2 | [TD-TC-029491.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-029491 | 3 | [TD-TC-029491.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | `DB  ` | Card Label (Totals) is not valid |
| TC-029530 | 1 | [TD-TC-029530.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3011` | Prompt Code is not valid |
| TC-029530 | 2 | [TD-TC-029530.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-029530 | 3 | [TD-TC-029530.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | `DB  ` | Card Label (Totals) is not valid |
| TC-029388 | 1 | [TD-TC-029388.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029388.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-029388 | 2 | [TD-TC-029388.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029388.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8011` | Prompt Code is not valid |
| TC-029404 | 1 | [TD-TC-029404.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029404.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-029404 | 2 | [TD-TC-029404.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029404.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `DB  ` | Card Label (Totals) is not valid |
| TC-029614 | 1 | [TD-TC-029614.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029614.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | `7011` | Prompt Code is not valid |
| TC-029614 | 2 | [TD-TC-029614.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029614.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `DB  ` | Card Label (Totals) is not valid |

### Expected behavior

- A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '011' = see Appendix E.
- A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.
- A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
- A value that meets: Transaction Type '8' = Purchase reversal; Card Type '011' = see Appendix E.
- A value that meets: Transaction Type '7' = Merchandise return; Card Type '011' = see Appendix E.

### Why this is a defect

- '3011' has Card Type '011', not 020 (Credit).
- 'DB  ' is not the CC bucket of a MasterCard Credit card.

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
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "7 Merchandise return Merchandise return/refund" ([ATL105 text line 29430](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29430))

**Test data excerpt - [TC-029491](#tc-029491), step 1, `TD-TC-029491.step1.auth-only.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '011' = see Appendix E.
```

<a id="d6"></a>

## Defect 6: 'Different terminal' negative tests use a terminal BUYPASS does not know

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (21 in the run) · **Defect id:** C-07 (also in 27-11 (49 test cases))

<details><summary>All 21 test cases of the run with this defect (click to expand)</summary>

[TC-029391](#tc-029391), [TC-029394](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L7), [TC-029409](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L20), [TC-029412](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L23), [TC-029427](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L36), [TC-029430](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L39), [TC-029445](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L52), [TC-029448](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L55), [TC-029478](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L79), [TC-029480](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L81), [TC-029517](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L111), [TC-029519](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L113), [TC-029552](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L139), [TC-029554](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L141), [TC-029587](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L167), [TC-029589](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L169), [TC-029610](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L187), [TC-029619](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L194), [TC-029628](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L201), [TC-029637](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L208), [TC-029696](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L251)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-029391](#tc-029391) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L4)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-029391.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029391.step1.purchase.json), [TD-TC-029391.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029391.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-029391 | 2 | [TD-TC-029391.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029391.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821002` | The 'different terminal' is a generated value not set up at BUYPASS |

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

**Test data excerpt - [TC-029391](#tc-029391), step 2, `TD-TC-029391.step2.reversal.json` (selected fields, actual then expected):**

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

<a id="d7"></a>

## Defect 7: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 9 shown (253 in the run) · **Defect id:** I-12 (also in 27-11 (102 test cases))

<details><summary>All 253 test cases of the run with this defect (click to expand)</summary>

[TC-029388](#tc-029388), [TC-029389](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L2), [TC-029390](#tc-029390), [TC-029391](#tc-029391), [TC-029392](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L5), [TC-029393](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L6), [TC-029394](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L7), [TC-029395](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L8), [TC-029396](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L9), [TC-029397](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L10), [TC-029398](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L11), [TC-029399](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L12), [TC-029400](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L13), [TC-029401](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L14), [TC-029402](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L15), [TC-029403](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L16), [TC-029404](#tc-029404), [TC-029407](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L18), [TC-029408](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L19), [TC-029409](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L20), [TC-029410](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L21), [TC-029411](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L22), [TC-029412](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L23), [TC-029413](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L24), [TC-029414](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L25), [TC-029415](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L26), [TC-029416](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L27), [TC-029417](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L28), [TC-029418](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L29), [TC-029419](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L30), [TC-029420](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L31), [TC-029421](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L32), [TC-029422](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L33), [TC-029425](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L34), [TC-029426](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L35), [TC-029427](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L36), [TC-029428](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L37), [TC-029429](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L38), [TC-029430](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L39), [TC-029431](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L40), [TC-029432](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L41), [TC-029433](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L42), [TC-029434](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L43), [TC-029435](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L44), [TC-029436](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L45), [TC-029437](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L46), [TC-029438](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L47), [TC-029439](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L48), [TC-029440](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L49), [TC-029443](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L50), [TC-029444](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L51), [TC-029445](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L52), [TC-029446](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L53), [TC-029447](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L54), [TC-029448](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L55), [TC-029449](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L56), [TC-029450](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L57), [TC-029451](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L58), [TC-029452](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L59), [TC-029453](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L60), [TC-029454](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L61), [TC-029455](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L62), [TC-029456](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L63), [TC-029457](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L64), [TC-029458](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L65), [TC-029461](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L66), [TC-029462](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L67), [TC-029463](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L68), [TC-029465](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L69), [TC-029466](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L70), [TC-029467](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L71), [TC-029468](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L72), [TC-029469](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L73), [TC-029471](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L74), [TC-029472](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L75), [TC-029473](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L76), [TC-029474](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L77), [TC-029477](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L78), [TC-029478](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L79), [TC-029479](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L80), [TC-029480](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L81), [TC-029481](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L82), [TC-029483](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L83), [TC-029484](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L84), [TC-029485](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L85), [TC-029486](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L86), [TC-029487](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L87), [TC-029488](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L88), [TC-029489](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L89), [TC-029490](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L90), [TC-029491](#tc-029491), [TC-029492](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L92), [TC-029493](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L93), [TC-029494](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L94), [TC-029495](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L95), [TC-029498](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L96), [TC-029499](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L97), [TC-029500](#tc-029500), [TC-029501](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L99), [TC-029502](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L100), [TC-029504](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L101), [TC-029505](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L102), [TC-029506](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L103), [TC-029507](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L104), [TC-029508](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L105), [TC-029510](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L106), [TC-029511](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L107), [TC-029512](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L108), [TC-029513](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L109), [TC-029516](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L110), [TC-029517](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L111), [TC-029518](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L112), [TC-029519](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L113), [TC-029520](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L114), [TC-029522](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L115), [TC-029523](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L116), [TC-029524](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L117), [TC-029525](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L118), [TC-029526](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L119), [TC-029527](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L120), [TC-029528](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L121), [TC-029529](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L122), [TC-029530](#tc-029530), [TC-029531](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L124), [TC-029532](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L125), [TC-029533](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L126), [TC-029534](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L127), [TC-029537](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L128), [TC-029539](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L129), [TC-029540](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L130), [TC-029541](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L131), [TC-029542](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L132), [TC-029543](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L133), [TC-029545](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L134), [TC-029546](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L135), [TC-029547](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L136), [TC-029548](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L137), [TC-029551](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L138), [TC-029552](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L139), [TC-029553](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L140), [TC-029554](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L141), [TC-029555](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L142), [TC-029557](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L143), [TC-029558](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L144), [TC-029559](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L145), [TC-029560](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L146), [TC-029561](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L147), [TC-029562](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L148), [TC-029563](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L149), [TC-029564](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L150), [TC-029565](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L151), [TC-029566](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L152), [TC-029567](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L153), [TC-029568](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L154), [TC-029569](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L155), [TC-029572](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L156), [TC-029574](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L157), [TC-029575](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L158), [TC-029576](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L159), [TC-029577](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L160), [TC-029578](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L161), [TC-029580](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L162), [TC-029581](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L163), [TC-029582](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L164), [TC-029583](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L165), [TC-029586](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L166), [TC-029587](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L167), [TC-029588](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L168), [TC-029589](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L169), [TC-029590](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L170), [TC-029592](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L171), [TC-029593](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L172), [TC-029594](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L173), [TC-029595](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L174), [TC-029596](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L175), [TC-029597](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L176), [TC-029598](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L177), [TC-029599](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L178), [TC-029600](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L179), [TC-029601](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L180), [TC-029602](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L181), [TC-029603](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L182), [TC-029604](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L183), [TC-029607](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L184), [TC-029608](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L185), [TC-029609](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L186), [TC-029610](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L187), [TC-029611](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L188), [TC-029612](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L189), [TC-029613](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L190), [TC-029614](#tc-029614), [TC-029617](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L192), [TC-029618](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L193), [TC-029619](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L194), [TC-029620](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L195), [TC-029621](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L196), [TC-029622](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L197), [TC-029623](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L198), [TC-029626](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L199), [TC-029627](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L200), [TC-029628](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L201), [TC-029629](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L202), [TC-029630](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L203), [TC-029631](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L204), [TC-029632](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L205), [TC-029635](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L206), [TC-029636](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L207), [TC-029637](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L208), [TC-029638](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L209), [TC-029639](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L210), [TC-029640](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L211), [TC-029641](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L212), [TC-029644](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L213), [TC-029645](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L214), [TC-029648](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L215), [TC-029649](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L216), [TC-029652](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L217), [TC-029653](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L218), [TC-029656](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L219), [TC-029657](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L220), [TC-029660](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L221), [TC-029661](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L222), [TC-029662](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L223), [TC-029663](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L224), [TC-029664](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L225), [TC-029665](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L226), [TC-029666](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L227), [TC-029667](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L228), [TC-029668](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L229), [TC-029669](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L230), [TC-029670](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L231), [TC-029671](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L232), [TC-029672](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L233), [TC-029673](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L234), [TC-029674](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L235), [TC-029675](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L236), [TC-029676](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L237), [TC-029678](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L238), [TC-029680](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L239), [TC-029682](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L240), [TC-029684](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L241), [TC-029685](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L242), [TC-029686](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L243), [TC-029687](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L244), [TC-029688](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L245), [TC-029689](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L246), [TC-029690](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L247), [TC-029691](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L248), [TC-029694](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L249), [TC-029695](#tc-029695) and 3 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-029390](#tc-029390) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L3)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-029390.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step1.purchase.json), [TD-TC-029390.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step2.reversal.json) |
| [TC-029695](#tc-029695) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L250)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Product Code sent empty → declined | Required field Product Code sent empty | [TD-TC-029695.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029695.json) |
| [TC-029491](#tc-029491) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L91)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-029491.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step1.auth-only.json), [TD-TC-029491.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step2.completion.json), [TD-TC-029491.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step3.totals.json) |
| [TC-029530](#tc-029530) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L123)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-029530.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step1.auth-only.json), [TD-TC-029530.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step2.completion.json), [TD-TC-029530.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step3.totals.json) |
| [TC-029500](#tc-029500) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L98)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America PayPoint Debit card (transaction not supported) -> declined | [TD-TC-029500.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029500.json) |
| [TC-029388](#tc-029388) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-029388.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029388.step1.purchase.json), [TD-TC-029388.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029388.step2.reversal.json) |
| [TC-029404](#tc-029404) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L17)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-029404.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029404.step1.purchase.json), [TD-TC-029404.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029404.step2.totals.json) |
| [TC-029391](#tc-029391) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L4)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-029391.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029391.step1.purchase.json), [TD-TC-029391.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029391.step2.reversal.json) |
| [TC-029614](#tc-029614) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L191)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-029614.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029614.step1.return.json), [TD-TC-029614.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029614.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-029390 | 1 | [TD-TC-029390.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5567077457111807` | Declared stand-in (awaiting_client_value): Account Number |
| TC-029390 | 1 | [TD-TC-029390.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `30071013300173268510` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-029390 | 1 | [TD-TC-029390.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `D216DE92C8DB7E6425FB8C668B532AF51AC2` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-029390 | 2 | [TD-TC-029390.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5567077457111807` | Declared stand-in (awaiting_client_value): Account Number |
| TC-029390 | 2 | [TD-TC-029390.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3007` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-029695 | 1 | [TD-TC-029695.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029695.json#L14) → `Standard Message Data Segment → AccountNumber` | `5561919731151727` | Declared stand-in (awaiting_client_value): Account Number |
| TC-029695 | 1 | [TD-TC-029695.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029695.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `32121018363582023610` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-029695 | 1 | [TD-TC-029695.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029695.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `5A7A407EE93BFE46C15C9295D6302188061D` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-029491 | 1 | [TD-TC-029491.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `5567528183785256` | Declared stand-in (awaiting_client_value): Account Number |
| TC-029491 | 1 | [TD-TC-029491.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `31021018593928618810` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-029491 | 1 | [TD-TC-029491.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `CED76114C50D6B615E534A9364C4221E42AD` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-029491 | 2 | [TD-TC-029491.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | `5567528183785256` | Declared stand-in (awaiting_client_value): Account Number |
| TC-029491 | 2 | [TD-TC-029491.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3102` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-029530 | 1 | [TD-TC-029530.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `5563459032794162` | Declared stand-in (awaiting_client_value): Account Number |
| TC-029530 | 1 | [TD-TC-029530.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `27112016425230918310` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-029530 | 1 | [TD-TC-029530.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `4A9872664A8A8511A87FBDF5FD310B594E8B` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-029530 | 2 | [TD-TC-029530.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | `5563459032794162` | Declared stand-in (awaiting_client_value): Account Number |
| TC-029530 | 2 | [TD-TC-029530.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `2711` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-029500 | 1 | [TD-TC-029500.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029500.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533459225102956` | Declared stand-in (awaiting_client_value): Account Number |
| TC-029500 | 1 | [TD-TC-029500.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029500.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3002` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-029388 | 1 | [TD-TC-029388.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029388.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560883614602423` | Declared stand-in (awaiting_client_value): Account Number |
| TC-029388 | 1 | [TD-TC-029388.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029388.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `27101019826397639110` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-029388 | 1 | [TD-TC-029388.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029388.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `A1CB1DB1229CF0C092CD47948B6D5CF1B95B` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-029388 | 2 | [TD-TC-029388.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029388.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560883614602423` | Declared stand-in (awaiting_client_value): Account Number |
| + 4 more with the same kind of finding: [TC-029388](#tc-029388), [TC-029404](#tc-029404), [TC-029391](#tc-029391), [TC-029614](#tc-029614) | | | | |

### Expected behavior

- Client to supply the value; recalculate the segment length when it is filled in.

### Why it matters

- Declared stand-in: test_data_meta/TD-TC-029390.step1.purchase.meta.json lists AccountNumber = '5567077457111807' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5567077457111807'.
- Declared stand-in: test_data_meta/TD-TC-029390.step1.purchase.meta.json lists CardDiscretionaryBlockData = '30071013300173268510' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '30071013300173268510'.
- Declared stand-in: test_data_meta/TD-TC-029390.step1.purchase.meta.json lists EncryptedPINBlockData = 'D216DE92C8DB7E6425FB8C668B532AF51AC2' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'D216DE92C8DB7E6425FB8C668B532AF51AC2'.
- Declared stand-in: test_data_meta/TD-TC-029390.step2.reversal.meta.json lists AccountNumber = '5567077457111807' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5567077457111807'.
- Declared stand-in: test_data_meta/TD-TC-029390.step2.reversal.meta.json lists CardDiscretionaryBlockData = '3007' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '3007'.
- Declared stand-in: test_data_meta/TD-TC-029695.meta.json lists AccountNumber = '5561919731151727' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5561919731151727'.
- Declared stand-in: test_data_meta/TD-TC-029695.meta.json lists CardDiscretionaryBlockData = '32121018363582023610' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '32121018363582023610'.
- Declared stand-in: test_data_meta/TD-TC-029695.meta.json lists EncryptedPINBlockData = '5A7A407EE93BFE46C15C9295D6302188061D' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '5A7A407EE93BFE46C15C9295D6302188061D'.
- Declared stand-in: test_data_meta/TD-TC-029491.step1.auth-only.meta.json lists AccountNumber = '5567528183785256' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5567528183785256'.
- Declared stand-in: test_data_meta/TD-TC-029491.step1.auth-only.meta.json lists CardDiscretionaryBlockData = '31021018593928618810' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '31021018593928618810'.
- Declared stand-in: test_data_meta/TD-TC-029491.step1.auth-only.meta.json lists EncryptedPINBlockData = 'CED76114C50D6B615E534A9364C4221E42AD' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'CED76114C50D6B615E534A9364C4221E42AD'.
- Declared stand-in: test_data_meta/TD-TC-029491.step2.completion.meta.json lists AccountNumber = '5567528183785256' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5567528183785256'.
- Declared stand-in: test_data_meta/TD-TC-029491.step2.completion.meta.json lists CardDiscretionaryBlockData = '3102' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '3102'.
- Declared stand-in: test_data_meta/TD-TC-029530.step1.auth-only.meta.json lists EncryptedPINBlockData = '4A9872664A8A8511A87FBDF5FD310B594E8B' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '4A9872664A8A8511A87FBDF5FD310B594E8B'.
- Declared stand-in: test_data_meta/TD-TC-029500.meta.json lists CardDiscretionaryBlockData = '3002' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '3002'.
- Declared stand-in: test_data_meta/TD-TC-029388.step1.purchase.meta.json lists EncryptedPINBlockData = 'A1CB1DB1229CF0C092CD47948B6D5CF1B95B' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'A1CB1DB1229CF0C092CD47948B6D5CF1B95B'.
- Declared stand-in: test_data_meta/TD-TC-029404.step1.purchase.meta.json lists EncryptedPINBlockData = 'EA0C75C99DB0294D89AE96D87B08CEAB54A3' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'EA0C75C99DB0294D89AE96D87B08CEAB54A3'.
- Declared stand-in: test_data_meta/TD-TC-029391.step1.purchase.meta.json lists EncryptedPINBlockData = '73FB614374145F55CC7BEE4794222CA8EF2F' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '73FB614374145F55CC7BEE4794222CA8EF2F'.
- Declared stand-in: test_data_meta/TD-TC-029614.step1.return.meta.json lists AccountNumber = '5569486696772360' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5569486696772360'.
- Declared stand-in: test_data_meta/TD-TC-029614.step1.return.meta.json lists CardDiscretionaryBlockData = '29081017723933040210' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '29081017723933040210'.
- Declared stand-in: test_data_meta/TD-TC-029614.step1.return.meta.json lists EncryptedPINBlockData = '68AB8880A95E90DF1C9FDE8579C58DC5E25C' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '68AB8880A95E90DF1C9FDE8579C58DC5E25C'.

### Acceptance criteria

- Client to supply the value; recalculate the segment length when it is filled in.

**Test data excerpt - [TC-029390](#tc-029390), step 1, `TD-TC-029390.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 14
"AccountNumber": "5567077457111807",
// expected
"AccountNumber": "5567077457111807",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
// actual - line 15
"CardDiscretionaryBlockData": "30071013300173268510",
// expected
"CardDiscretionaryBlockData": "30071013300173268510",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
// actual - line 16
"EncryptedPINBlockData": "D216DE92C8DB7E6425FB8C668B532AF51AC2",
// expected
"EncryptedPINBlockData": "D216DE92C8DB7E6425FB8C668B532AF51AC2",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d8"></a>

## Defect 8: Totals Request device versions are generated placeholders

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 4 shown (32 in the run) · **Defect id:** I-05 (also in 27-11 (74 test cases))

<details><summary>All 32 test cases of the run with this defect (click to expand)</summary>

[TC-029403](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L16), [TC-029404](#tc-029404), [TC-029421](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L32), [TC-029422](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L33), [TC-029439](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L48), [TC-029440](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L49), [TC-029457](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L64), [TC-029458](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L65), [TC-029490](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L90), [TC-029491](#tc-029491), [TC-029492](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L92), [TC-029529](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L122), [TC-029530](#tc-029530), [TC-029531](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L124), [TC-029564](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L150), [TC-029565](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L151), [TC-029566](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L152), [TC-029599](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L178), [TC-029600](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L179), [TC-029601](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L180), [TC-029613](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L190), [TC-029614](#tc-029614), [TC-029622](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L197), [TC-029623](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L198), [TC-029631](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L204), [TC-029632](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L205), [TC-029640](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L211), [TC-029641](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L212), [TC-029645](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L214), [TC-029649](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L216), [TC-029653](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L218), [TC-029657](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L220)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-029491](#tc-029491) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L91)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-029491.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step1.auth-only.json), [TD-TC-029491.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step2.completion.json), [TD-TC-029491.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step3.totals.json) |
| [TC-029530](#tc-029530) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L123)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-029530.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step1.auth-only.json), [TD-TC-029530.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step2.completion.json), [TD-TC-029530.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step3.totals.json) |
| [TC-029404](#tc-029404) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L17)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-029404.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029404.step1.purchase.json), [TD-TC-029404.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029404.step2.totals.json) |
| [TC-029614](#tc-029614) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L191)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-029614.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029614.step1.return.json), [TD-TC-029614.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029614.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-029491 | 3 | [TD-TC-029491.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step3.totals.json#L5) → `Totals Data Segment` | `B0BP36FZ, V5C1IHFR, F8M3IEGV` | The device version fields of the Totals Request are generated values |
| TC-029530 | 3 | [TD-TC-029530.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step3.totals.json#L5) → `Totals Data Segment` | `TKV44LOL, HZMC2ONT, YCJD6DML` | The device version fields of the Totals Request are generated values |
| TC-029404 | 2 | [TD-TC-029404.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029404.step2.totals.json#L5) → `Totals Data Segment` | `7BOZFT1D, 3RHA9RVA, ZGWJZDZW` | The device version fields of the Totals Request are generated values |
| TC-029614 | 2 | [TD-TC-029614.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029614.step2.totals.json#L5) → `Totals Data Segment` | `5XLYH48X, 714AA60G, 295BXPEN` | The device version fields of the Totals Request are generated values |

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

**Test data excerpt - [TC-029491](#tc-029491), step 3, `TD-TC-029491.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d9"></a>

## Defect 9: Totals: Authorization Only (AO) bucket after the flow

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 2 shown (4 in the run) · **Defect id:** S-02 (also in 27-11 (10 test cases))

<details><summary>All 4 test cases of the run with this defect (click to expand)</summary>

[TC-029491](#tc-029491), [TC-029530](#tc-029530), [TC-029565](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L151), [TC-029600](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L179)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-029491](#tc-029491) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L91)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-029491.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step1.auth-only.json), [TD-TC-029491.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step2.completion.json), [TD-TC-029491.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step3.totals.json) |
| [TC-029530](#tc-029530) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L123)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-029530.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step1.auth-only.json), [TD-TC-029530.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step2.completion.json), [TD-TC-029530.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-029491 | 3 | [TD-TC-029491.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step3.totals.json#L5) → `Totals Data Segment` | `DB  ` | The Authorization Only step has no AO bucket in the totals |
| TC-029530 | 3 | [TD-TC-029530.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step3.totals.json#L5) → `Totals Data Segment` | `DB  ` | The Authorization Only step has no AO bucket in the totals |

### Expected behavior

- Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.

### Why it matters

- Section 12.6 lists Preauthorization (AO) as bucket 4, and the grand total leaves the AO bucket out. This flow has an approved Authorization Only, but only the DB bucket is sent. ATL105 says cancellations subtract from the AO bucket; it does not say whether a completed authorization stays in it.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" ([ATL105 text line 3719](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3719))

**Test data excerpt - [TC-029491](#tc-029491), step 3, `TD-TC-029491.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d10"></a>

## Defect 10: Expected Response Code not stated for a step, or several codes accepted

**Priority:** Medium · **Kind:** Test case issue to correct · **Test cases:** 2 shown (96 in the run) · **Defect id:** C-04 (also in 27-11 (299 test cases))

<details><summary>All 96 test cases of the run with this defect (click to expand)</summary>

[TC-029388](#tc-029388), [TC-029396](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L9), [TC-029397](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L10), [TC-029398](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L11), [TC-029400](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L13), [TC-029401](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L14), [TC-029402](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L15), [TC-029403](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L16), [TC-029414](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L25), [TC-029415](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L26), [TC-029416](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L27), [TC-029418](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L29), [TC-029419](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L30), [TC-029420](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L31), [TC-029421](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L32), [TC-029432](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L41), [TC-029433](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L42), [TC-029434](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L43), [TC-029436](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L45), [TC-029437](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L46), [TC-029438](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L47), [TC-029439](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L48), [TC-029450](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L57), [TC-029451](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L58), [TC-029452](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L59), [TC-029454](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L61), [TC-029455](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L62), [TC-029456](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L63), [TC-029457](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L64), [TC-029461](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L66), [TC-029483](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L83), [TC-029485](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L85), [TC-029486](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L86), [TC-029489](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L89), [TC-029490](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L90), [TC-029501](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L99), [TC-029522](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L115), [TC-029524](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L117), [TC-029525](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L118), [TC-029528](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L121), [TC-029529](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L122), [TC-029557](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L143), [TC-029559](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L145), [TC-029560](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L146), [TC-029563](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L149), [TC-029564](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L150), [TC-029592](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L171), [TC-029594](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L173), [TC-029595](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L174), [TC-029598](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L177), [TC-029599](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L178), [TC-029607](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L184), [TC-029608](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L185), [TC-029609](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L186), [TC-029610](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L187), [TC-029611](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L188), [TC-029612](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L189), [TC-029613](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L190), [TC-029614](#tc-029614), [TC-029617](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L192), [TC-029618](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L193), [TC-029619](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L194), [TC-029620](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L195), [TC-029621](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L196), [TC-029622](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L197), [TC-029623](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L198), [TC-029626](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L199), [TC-029627](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L200), [TC-029628](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L201), [TC-029629](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L202), [TC-029630](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L203), [TC-029631](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L204), [TC-029632](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L205), [TC-029635](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L206), [TC-029636](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L207), [TC-029637](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L208), [TC-029638](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L209), [TC-029639](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L210), [TC-029640](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L211), [TC-029641](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L212), [TC-029644](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L213), [TC-029645](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L214), [TC-029648](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L215), [TC-029649](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L216), [TC-029652](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L217), [TC-029653](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L218), [TC-029656](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L219), [TC-029657](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L220), [TC-029669](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L230), [TC-029671](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L232), [TC-029673](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L234), [TC-029675](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L236), [TC-029684](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L241), [TC-029685](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L242), [TC-029686](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L243), [TC-029687](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L244)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-029388](#tc-029388) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-029388.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029388.step1.purchase.json), [TD-TC-029388.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029388.step2.reversal.json) |
| [TC-029614](#tc-029614) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L191)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-029614.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029614.step1.return.json), [TD-TC-029614.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029614.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-029388 | - | test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)` | `expected_response.response_code (step 2)` = `null` | The test case accepts several Response Codes instead of one |
| TC-029614 | - | test case record [test_cases.jsonl line 191](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L191) → `step 1 expected_response` | `step 1 expected_response` = `null` | The test case does not state the expected Response Code |

### Expected behavior

- State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
- State the expected Response Code for this transaction type (from BUYPASS or a reference run).

### Why it matters

- The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.
- The expected response is left open ('?'), so a run cannot pass or fail on the Response Code. Element 83 has a separate approval code for each kind of transaction.

### Acceptance criteria

- State the expected Response Code (from BUYPASS or a reference run).

**Specification reference (ATL105, word for word):**

- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "0 Approved—Purchase/Capture" ([ATL105 text line 23207](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23207))
- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "2 Approved—Authorization only" ([ATL105 text line 23210](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23210))

<a id="d11"></a>

## Defect 11: Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (4 in the run) · **Defect id:** S-06 (also in 27-11 (8 test cases))

<details><summary>All 4 test cases of the run with this defect (click to expand)</summary>

[TC-029614](#tc-029614), [TC-029623](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L198), [TC-029632](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L205), [TC-029641](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L212)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-029614](#tc-029614) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L191)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-029614.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029614.step1.return.json), [TD-TC-029614.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029614.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-029614 | 2 | [TD-TC-029614.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029614.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

### Why it matters

- Section 9.2: a Merchandise Return increases the count and decreases the dollar amount, so the card bucket nets to count 00001 and amount -$15.00. Card Type Total Amount (Element 15) is a fixed-length unsigned 8-digit amount and ATL105 does not say how a negative net amount is sent; the file sends 00000000.

### Acceptance criteria

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places" ([ATL105 text line 21868](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21868))

**Test data excerpt - [TC-029614](#tc-029614), step 2, `TD-TC-029614.step2.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; S-06: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
```

<a id="d12"></a>

## Defect 12: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Priority:** Low · **Kind:** Citation issue · **Test cases:** 1 shown (17 in the run) · **Defect id:** Q-03 (also in 27-11 (95 test cases))

<details><summary>All 17 test cases of the run with this defect (click to expand)</summary>

[TC-029463](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L68), [TC-029471](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L74), [TC-029481](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L82), [TC-029502](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L100), [TC-029510](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L106), [TC-029520](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L114), [TC-029537](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L128), [TC-029545](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L134), [TC-029555](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L142), [TC-029572](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L156), [TC-029580](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L162), [TC-029590](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L170), [TC-029694](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L249), [TC-029695](#tc-029695), [TC-029696](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L251), [TC-029698](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L252), [TC-029700](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L253)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-029695](#tc-029695) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L250)) | `pending_sme` | BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Product Code sent empty → declined | Required field Product Code sent empty | [TD-TC-029695.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029695.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-029695 | - | test case record [test_cases.jsonl line 250](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L250) → `spec_basis[1]` | `spec_basis[1]` = `p.400: "Product Code: N max 3"` | The quote cited for p.400 is not word-for-word in ATL105 |

### Expected behavior

- Quote the text exactly as it appears on the page.

### Why it matters

- The test case quotes "Product Code: N max 3" for p.400. Not word-for-word: all its words are on the cited page, but not in this form.

**BA explanation:** "Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule."

### Acceptance criteria

- Every spec_basis quote is ATL105 text, word for word, on the cited page and about this transaction.

<a id="not-defects"></a>

## Not defects (shown so they are not raised again)

One row per kind of finding with its first example; each test case section below lists its own.

| Kind | Finding (first example) | Test cases | Actual | Where | Why it is correct |
|---|---|---|---|---|---|
| Information | Join Account Number and expiry with '=' in the wire message | [TC-029390](#tc-029390), [TC-029491](#tc-029491), [TC-029530](#tc-029530), [TC-029500](#tc-029500), [TC-029388](#tc-029388), [TC-029391](#tc-029391) | `5567077457111807 / 3007` | [TD-TC-029390.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step2.reversal.json#L14), [TD-TC-029390.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5567077457111807=3007. No change in the test data. |
| Intended violation of a negative test (correct) | Step 2: same sequence number as the original - check failed | [TC-029390](#tc-029390) | `000002` | [TD-TC-029390.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `293901`). |
| Intended violation of a negative test (correct) | Approval Number is empty | [TC-029500](#tc-029500) | `(empty)` | [TD-TC-029500.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029500.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Approval Number.`). |
| Intended violation of a negative test (correct) | Step 2: same terminal as the original - check failed | [TC-029391](#tc-029391) | `JX41894821002` | [TD-TC-029391.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029391.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `JX41894821001`). |

<a id="test-data"></a>

## Test data - actual and expected, per test case

For each test case: its findings (actual value, where it is, what it should be), the test data as delivered (click to expand) and the expected test data - the same file with every change; each changed line ends with a `//` comment naming the defect id. Values in `<...>` must come from the client, BUYPASS or the previous response.

<a id="tc-029390"></a>

### TC-029390 (BR42_TS1_TC3) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8011` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 3](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L3) · **Every field against ATL105:** [Result_MD_Folder/TC-029390.md](Result_MD_Folder/TC-029390.md) · **Step-by-step guide:** [TC-029390-Manual-Validation.md](Manual%20Validation/TC-029390-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-029390.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8011` | [TD-TC-029390.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '011' = see Appendix E. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-029390.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step1.purchase.json#L9), [TD-TC-029390.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567077457111807` | [TD-TC-029390.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `30071013300173268510` | [TD-TC-029390.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `D216DE92C8DB7E6425FB8C668B532AF51AC2` | [TD-TC-029390.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567077457111807` | [TD-TC-029390.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3007` | [TD-TC-029390.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-029390.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `293901`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5567077457111807 / 3007` | [TD-TC-029390.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step2.reversal.json#L14), [TD-TC-029390.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5567077457111807=3007. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-029390.step1.purchase.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "5567077457111807",
      "CardDiscretionaryBlockData": "30071013300173268510",
      "EncryptedPINBlockData": "D216DE92C8DB7E6425FB8C668B532AF51AC2",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "293901",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<details open><summary>Test data - expected, step 1: TD-TC-029390.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",  // I-01: recalculate: 111 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "5567077457111807",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "30071013300173268510",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "D216DE92C8DB7E6425FB8C668B532AF51AC2",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "293901",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<details><summary>Test data - actual, step 2: TD-TC-029390.step2.reversal.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "011"
      },
      "AccountNumber": "5567077457111807",
      "CardDiscretionaryBlockData": "3007",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "JDBT63",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<details open><summary>Test data - expected, step 2: TD-TC-029390.step2.reversal.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // I-01: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '011' = see Appendix E.
        "TransactionType": "8",
        "CardType": "011"
      },
      "AccountNumber": "5567077457111807",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3007",  // INFO: the wire message sends AccountNumber '=' this value: 5567077457111807=3007; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('293901') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "JDBT63",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<a id="tc-029695"></a>

### TC-029695 (BR42_TS13_TC1) - Required field Product Code sent empty

**Test name:** BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Product Code sent empty → declined. **What the test does:** step 1 sends `E011` (Balance Inquiry), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 250](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L250) · **Every field against ATL105:** [Result_MD_Folder/TC-029695.md](Result_MD_Folder/TC-029695.md) · **Step-by-step guide:** [TC-029695-Manual-Validation.md](Manual%20Validation/TC-029695-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `E011` | [TD-TC-029695.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029695.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'E' = Balance Inquiry; Card Type '011' = see Appendix E. |
| D-09 | Table 005 value is not valid | Test data defect | `021` | [TD-TC-029695.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029695.json#L27) → `Variable Information Data Segment → VariableInformationSection[0]` | 021 |
| Q-03 | The quote cited for p.400 is not word-for-word in ATL105 | Citation issue | `spec_basis[1]` = `p.400: "Product Code: N max 3"` | test case record [test_cases.jsonl line 250](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L250) → `spec_basis[1]` | Quote the text exactly as it appears on the page. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-029695.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029695.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5561919731151727` | [TD-TC-029695.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029695.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `32121018363582023610` | [TD-TC-029695.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029695.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `5A7A407EE93BFE46C15C9295D6302188061D` | [TD-TC-029695.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029695.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-029695.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "120",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "E",
        "CardType": "011"
      },
      "AccountNumber": "5561919731151727",
      "CardDiscretionaryBlockData": "32121018363582023610",
      "EncryptedPINBlockData": "5A7A407EE93BFE46C15C9295D6302188061D",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "296951",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<details open><summary>Test data - expected, step 1: TD-TC-029695.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "120",  // I-01: recalculate: 107 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type 'E' = Balance Inquiry; Card Type '011' = see Appendix E.
        "TransactionType": "E",
        "CardType": "011"
      },
      "AccountNumber": "5561919731151727",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "32121018363582023610",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "5A7A407EE93BFE46C15C9295D6302188061D",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "296951",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<a id="tc-029491"></a>

### TC-029491 (BR42_TS5_TC26) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3011` (POS Authorization Only), expected Response Code `2`; step 2 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 91](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L91) · **Every field against ATL105:** [Result_MD_Folder/TC-029491.md](Result_MD_Folder/TC-029491.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `3011` | [TD-TC-029491.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '011' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-029491.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `DB  ` | [TD-TC-029491.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-029491.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `B0BP36FZ, V5C1IHFR, F8M3IEGV` | [TD-TC-029491.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-029491.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step1.auth-only.json#L9), [TD-TC-029491.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567528183785256` | [TD-TC-029491.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `31021018593928618810` | [TD-TC-029491.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `CED76114C50D6B615E534A9364C4221E42AD` | [TD-TC-029491.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567528183785256` | [TD-TC-029491.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3102` | [TD-TC-029491.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `DB  ` | [TD-TC-029491.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5567528183785256 / 3102` | [TD-TC-029491.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step2.completion.json#L14), [TD-TC-029491.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5567528183785256=3102. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-029491.step1.auth-only.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "011"
      },
      "AccountNumber": "5567528183785256",
      "CardDiscretionaryBlockData": "31021018593928618810",
      "EncryptedPINBlockData": "CED76114C50D6B615E534A9364C4221E42AD",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "294911",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<details open><summary>Test data - expected, step 1: TD-TC-029491.step1.auth-only.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",  // I-01: recalculate: 111 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '011' = see Appendix E.
        "TransactionType": "3",
        "CardType": "011"
      },
      "AccountNumber": "5567528183785256",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "31021018593928618810",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "CED76114C50D6B615E534A9364C4221E42AD",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "294911",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<details><summary>Test data - actual, step 2: TD-TC-029491.step2.completion.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "5567528183785256",
      "CardDiscretionaryBlockData": "3102",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "294911",
      "ApprovalNumber": "FQYKRC",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<details open><summary>Test data - expected, step 2: TD-TC-029491.step2.completion.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // I-01: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "5567528183785256",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3102",  // INFO: the wire message sends AccountNumber '=' this value: 5567528183785256=3102; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "294911",
      "ApprovalNumber": "FQYKRC",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<details><summary>Test data - actual, step 3: TD-TC-029491.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "B0BP36FZ",
      "SoftwareVersion": "V5C1IHFR",
      "FirmwareVersion": "F8M3IEGV",
      "SequenceNumber": "294912",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "DB  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 3: TD-TC-029491.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "B0BP36FZ",
      "SoftwareVersion": "V5C1IHFR",
      "FirmwareVersion": "F8M3IEGV",
      "SequenceNumber": "294912",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "DB  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<a id="tc-029530"></a>

### TC-029530 (BR42_TS6_TC24) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3011` (POS Authorization Only), expected Response Code `2`; step 2 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 123](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L123) · **Every field against ATL105:** [Result_MD_Folder/TC-029530.md](Result_MD_Folder/TC-029530.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `3011` | [TD-TC-029530.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '011' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-029530.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `DB  ` | [TD-TC-029530.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-029530.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `TKV44LOL, HZMC2ONT, YCJD6DML` | [TD-TC-029530.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-029530.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step1.auth-only.json#L9), [TD-TC-029530.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5563459032794162` | [TD-TC-029530.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `27112016425230918310` | [TD-TC-029530.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `4A9872664A8A8511A87FBDF5FD310B594E8B` | [TD-TC-029530.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5563459032794162` | [TD-TC-029530.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2711` | [TD-TC-029530.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `DB  ` | [TD-TC-029530.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5563459032794162 / 2711` | [TD-TC-029530.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step2.completion.json#L14), [TD-TC-029530.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5563459032794162=2711. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-029530.step1.auth-only.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "011"
      },
      "AccountNumber": "5563459032794162",
      "CardDiscretionaryBlockData": "27112016425230918310",
      "EncryptedPINBlockData": "4A9872664A8A8511A87FBDF5FD310B594E8B",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "295301",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<details open><summary>Test data - expected, step 1: TD-TC-029530.step1.auth-only.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",  // I-01: recalculate: 111 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '011' = see Appendix E.
        "TransactionType": "3",
        "CardType": "011"
      },
      "AccountNumber": "5563459032794162",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "27112016425230918310",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "4A9872664A8A8511A87FBDF5FD310B594E8B",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "295301",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<details><summary>Test data - actual, step 2: TD-TC-029530.step2.completion.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "5563459032794162",
      "CardDiscretionaryBlockData": "2711",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "295301",
      "ApprovalNumber": "H4S2L7",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<details open><summary>Test data - expected, step 2: TD-TC-029530.step2.completion.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // I-01: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "5563459032794162",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2711",  // INFO: the wire message sends AccountNumber '=' this value: 5563459032794162=2711; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "295301",
      "ApprovalNumber": "H4S2L7",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<details><summary>Test data - actual, step 3: TD-TC-029530.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "TKV44LOL",
      "SoftwareVersion": "HZMC2ONT",
      "FirmwareVersion": "YCJD6DML",
      "SequenceNumber": "295302",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "DB  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 3: TD-TC-029530.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "TKV44LOL",
      "SoftwareVersion": "HZMC2ONT",
      "FirmwareVersion": "YCJD6DML",
      "SequenceNumber": "295302",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "DB  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<a id="tc-029500"></a>

### TC-029500 (BR42_TS5_TC33) - Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America PayPoint Debit card (transaction not supported) -> declined

**Test name:** BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm). **What the test does:** step 1 sends `C011` (Mail/Phone Reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 98](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L98) · **Every field against ATL105:** [Result_MD_Folder/TC-029500.md](Result_MD_Folder/TC-029500.md) · **Step-by-step guide:** [TC-029500-Manual-Validation.md](Manual%20Validation/TC-029500-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `C011` | [TD-TC-029500.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029500.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '011' = see Appendix E. |
| C-02 | The rule this negative test claims to break is not in ATL105 | Test case defect | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America PayPoint Debit card (transaction not supported) -> declined`; expected Response Code `1` | test case record [test_cases.jsonl line 98](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L98) → `test_objective` | Remove or rewrite the test around a rule ATL105 states. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-029500.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029500.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533459225102956` | [TD-TC-029500.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029500.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3002` | [TD-TC-029500.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029500.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Approval Number is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-029500.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029500.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Approval Number.`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5533459225102956 / 3002` | [TD-TC-029500.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029500.json#L14), [TD-TC-029500.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029500.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5533459225102956=3002. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-029500.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "C",
        "CardType": "011"
      },
      "AccountNumber": "5533459225102956",
      "CardDiscretionaryBlockData": "3002",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "295001",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<details open><summary>Test data - expected, step 1: TD-TC-029500.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {  // C-02: no change to the request - what must change is the test (its premise and the expected decline); see the finding
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // I-01: recalculate: 059 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '011' = see Appendix E.
        "TransactionType": "C",
        "CardType": "011"
      },
      "AccountNumber": "5533459225102956",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3002",  // INFO: the wire message sends AccountNumber '=' this value: 5533459225102956=3002; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "295001",
      "ApprovalNumber": "",  // N-01: different from step None ('Populate Approval Number.') on purpose - the rule this negative test breaks; keep
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<a id="tc-029388"></a>

### TC-029388 (BR42_TS1_TC1) - Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier

**Test name:** BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved. **What the test does:** step 1 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8011` (Purchase reversal), expected Response Code 0/2.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L1) · **Every field against ATL105:** [Result_MD_Folder/TC-029388.md](Result_MD_Folder/TC-029388.md) · **Step-by-step guide:** [TC-029388-Manual-Validation.md](Manual%20Validation/TC-029388-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-029388.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029388.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `8011` | [TD-TC-029388.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029388.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '011' = see Appendix E. |
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 2)` = `null` | test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-029388.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029388.step1.purchase.json#L9), [TD-TC-029388.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029388.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560883614602423` | [TD-TC-029388.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029388.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `27101019826397639110` | [TD-TC-029388.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029388.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `A1CB1DB1229CF0C092CD47948B6D5CF1B95B` | [TD-TC-029388.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029388.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560883614602423` | [TD-TC-029388.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029388.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2710` | [TD-TC-029388.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029388.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560883614602423 / 2710` | [TD-TC-029388.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029388.step2.reversal.json#L14), [TD-TC-029388.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029388.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560883614602423=2710. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-029388.step1.purchase.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "5560883614602423",
      "CardDiscretionaryBlockData": "27101019826397639110",
      "EncryptedPINBlockData": "A1CB1DB1229CF0C092CD47948B6D5CF1B95B",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "293881",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<details open><summary>Test data - expected, step 1: TD-TC-029388.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",  // I-01: recalculate: 111 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "5560883614602423",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "27101019826397639110",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "A1CB1DB1229CF0C092CD47948B6D5CF1B95B",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "293881",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<details><summary>Test data - actual, step 2: TD-TC-029388.step2.reversal.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "011"
      },
      "AccountNumber": "5560883614602423",
      "CardDiscretionaryBlockData": "2710",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "293881",
      "ApprovalNumber": "VGVYZZ",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<details open><summary>Test data - expected, step 2: TD-TC-029388.step2.reversal.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // I-01: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '011' = see Appendix E.
        "TransactionType": "8",
        "CardType": "011"
      },
      "AccountNumber": "5560883614602423",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2710",  // INFO: the wire message sends AccountNumber '=' this value: 5560883614602423=2710; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "293881",
      "ApprovalNumber": "VGVYZZ",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<a id="tc-029404"></a>

### TC-029404 (BR42_TS1_TC17) - Running total / state: Purchase/Capture approved -> Totals Request

**Test name:** BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 17](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L17) · **Every field against ATL105:** [Result_MD_Folder/TC-029404.md](Result_MD_Folder/TC-029404.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-029404.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029404.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `DB  ` | [TD-TC-029404.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029404.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `7BOZFT1D, 3RHA9RVA, ZGWJZDZW` | [TD-TC-029404.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029404.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-029404.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029404.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532735036667886` | [TD-TC-029404.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029404.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `30081017618833385710` | [TD-TC-029404.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029404.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `EA0C75C99DB0294D89AE96D87B08CEAB54A3` | [TD-TC-029404.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029404.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-029404.step1.purchase.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "5532735036667886",
      "CardDiscretionaryBlockData": "30081017618833385710",
      "EncryptedPINBlockData": "EA0C75C99DB0294D89AE96D87B08CEAB54A3",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "294041",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<details open><summary>Test data - expected, step 1: TD-TC-029404.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",  // I-01: recalculate: 111 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "5532735036667886",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "30081017618833385710",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "EA0C75C99DB0294D89AE96D87B08CEAB54A3",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "294041",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<details><summary>Test data - actual, step 2: TD-TC-029404.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "7BOZFT1D",
      "SoftwareVersion": "3RHA9RVA",
      "FirmwareVersion": "ZGWJZDZW",
      "SequenceNumber": "294042",
      "CurrencyCode": "840",
      "GrandTotal": "00001500",
      "CardLabel": "DB  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00001500"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-029404.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "7BOZFT1D",
      "SoftwareVersion": "3RHA9RVA",
      "FirmwareVersion": "ZGWJZDZW",
      "SequenceNumber": "294042",
      "CurrencyCode": "840",
      "GrandTotal": "00001500",
      "CardLabel": "DB  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00001500"
    }
  }
}
```

</details>

<a id="tc-029391"></a>

### TC-029391 (BR42_TS1_TC4) - Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined

**Test name:** BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm). **What the test does:** step 1 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8011` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 4](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L4) · **Every field against ATL105:** [Result_MD_Folder/TC-029391.md](Result_MD_Folder/TC-029391.md) · **Step-by-step guide:** [TC-029391-Manual-Validation.md](Manual%20Validation/TC-029391-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-029391.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029391.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8011` | [TD-TC-029391.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029391.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '011' = see Appendix E. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-029391.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029391.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5569126282454342` | [TD-TC-029391.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029391.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `28111012408150347210` | [TD-TC-029391.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029391.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `73FB614374145F55CC7BEE4794222CA8EF2F` | [TD-TC-029391.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029391.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5569126282454342` | [TD-TC-029391.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029391.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2811` | [TD-TC-029391.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029391.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| C-07 | The 'different terminal' is a generated value not set up at BUYPASS | To confirm with BUYPASS / SME | `JX41894821002` | [TD-TC-029391.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029391.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Use a second real terminal of the same merchant. |
| N-01 | Step 2: same terminal as the original - check failed | Intended violation of a negative test (correct) | `JX41894821002` | [TD-TC-029391.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029391.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `JX41894821001`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5569126282454342 / 2811` | [TD-TC-029391.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029391.step2.reversal.json#L14), [TD-TC-029391.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029391.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5569126282454342=2811. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-029391.step1.purchase.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "5569126282454342",
      "CardDiscretionaryBlockData": "28111012408150347210",
      "EncryptedPINBlockData": "73FB614374145F55CC7BEE4794222CA8EF2F",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "293911",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<details open><summary>Test data - expected, step 1: TD-TC-029391.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",  // I-01: recalculate: 111 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "5569126282454342",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "28111012408150347210",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "73FB614374145F55CC7BEE4794222CA8EF2F",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "293911",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<details><summary>Test data - actual, step 2: TD-TC-029391.step2.reversal.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821002",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "011"
      },
      "AccountNumber": "5569126282454342",
      "CardDiscretionaryBlockData": "2811",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "293911",
      "ApprovalNumber": "7ITCPB",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<details open><summary>Test data - expected, step 2: TD-TC-029391.step2.reversal.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // C-07: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<second Terminal Identifier of the same merchant, assigned by BUYPASS>",  // N-01: different from step 1 ('JX41894821001') on purpose - the rule this negative test breaks; keep; C-07: a second real terminal of the same merchant (still different from step 1)
      "PromptCode": {  // D-09: A value that meets: Transaction Type '8' = Purchase reversal; Card Type '011' = see Appendix E.
        "TransactionType": "8",
        "CardType": "011"
      },
      "AccountNumber": "5569126282454342",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2811",  // INFO: the wire message sends AccountNumber '=' this value: 5569126282454342=2811; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "293911",
      "ApprovalNumber": "7ITCPB",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<a id="tc-029614"></a>

### TC-029614 (BR42_TS9_TC8) - Running total / state: Merchandise Return approved -> Totals Request

**Test name:** BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `7011` (Merchandise return), expected Response Code 0/2; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 191](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L191) · **Every field against ATL105:** [Result_MD_Folder/TC-029614.md](Result_MD_Folder/TC-029614.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `7011` | [TD-TC-029614.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029614.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '7' = Merchandise return; Card Type '011' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `DB  ` | [TD-TC-029614.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029614.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 1 expected_response` = `null` | test case record [test_cases.jsonl line 191](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L191) → `step 1 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `5XLYH48X, 714AA60G, 295BXPEN` | [TD-TC-029614.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029614.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-029614.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029614.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5569486696772360` | [TD-TC-029614.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029614.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `29081017723933040210` | [TD-TC-029614.step1.return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029614.step1.return.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `68AB8880A95E90DF1C9FDE8579C58DC5E25C` | [TD-TC-029614.step1.return.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029614.step1.return.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-06 | The totals do not match the transactions of the flow | To confirm with BUYPASS / SME | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-029614.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029614.step2.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS how a negative net amount is reported in the Totals Request. |

<details><summary>Test data - actual, step 1: TD-TC-029614.step1.return.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "011"
      },
      "AccountNumber": "5569486696772360",
      "CardDiscretionaryBlockData": "29081017723933040210",
      "EncryptedPINBlockData": "68AB8880A95E90DF1C9FDE8579C58DC5E25C",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "296141",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<details open><summary>Test data - expected, step 1: TD-TC-029614.step1.return.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",  // I-01: recalculate: 111 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '7' = Merchandise return; Card Type '011' = see Appendix E.
        "TransactionType": "7",
        "CardType": "011"
      },
      "AccountNumber": "5569486696772360",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "29081017723933040210",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "68AB8880A95E90DF1C9FDE8579C58DC5E25C",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "296141",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<details><summary>Test data - actual, step 2: TD-TC-029614.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "5XLYH48X",
      "SoftwareVersion": "714AA60G",
      "FirmwareVersion": "295BXPEN",
      "SequenceNumber": "296142",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "DB  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-029614.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "5XLYH48X",
      "SoftwareVersion": "714AA60G",
      "FirmwareVersion": "295BXPEN",
      "SequenceNumber": "296142",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "DB  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

## How to demonstrate the defects during the BA discussion

1. **Other negative tests that break a second rule besides the one under test** - open [TC-029390](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L3) and read the test name and objective, then open [TD-TC-029390.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode`: actual `0011`; expected: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.
2. **Totals Request does not match the transactions of the flow** - open [TC-029491](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L91) and read the test name and objective, then open [TD-TC-029491.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step3.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Count 00001, amount 00001500, grand total 00001500
3. **Negative tests whose premise is not in ATL105 - the expected decline is not justified** - open [TC-029500](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L98) and read the test name and objective, then open test case record [test_cases.jsonl line 98](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L98) → `test_objective`: actual `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America PayPoint Debit card (transaction not supported) -> declined`; expected Response Code `1`; expected: Remove or rewrite the test around a rule ATL105 states.
4. **The Terminal Identifier is a generated placeholder, yet the test cases are marked ready** - open [TC-029390](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L3) and read the test name and objective, then open [TD-TC-029390.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step1.purchase.json#L9), [TD-TC-029390.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821001`; expected: Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
5. **Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)** - open [TC-029491](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L91) and read the test name and objective, then open [TD-TC-029491.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode`: actual `3011`; expected: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '011' = see Appendix E.
6. **'Different terminal' negative tests use a terminal BUYPASS does not know** - open [TC-029391](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L4) and read the test name and objective, then open [TD-TC-029391.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029391.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821002`; expected: Use a second real terminal of the same merchant.
7. **Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)** - open [TC-029390](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L3) and read the test name and objective, then open [TD-TC-029390.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber`: actual `5567077457111807`; expected: Client to supply the value; recalculate the segment length when it is filled in.
8. **Totals Request device versions are generated placeholders** - open [TC-029491](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L91) and read the test name and objective, then open [TD-TC-029491.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step3.totals.json#L5) → `Totals Data Segment`: actual `B0BP36FZ, V5C1IHFR, F8M3IEGV`; expected: Use the versions of the certified device that runs the test.
9. **Totals: Authorization Only (AO) bucket after the flow** - open [TC-029491](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L91) and read the test name and objective, then open [TD-TC-029491.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step3.totals.json#L5) → `Totals Data Segment`: actual `DB  `; expected: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
10. **Expected Response Code not stated for a step, or several codes accepted** - open [TC-029388](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L1) and read the test name and objective, then open test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)`: actual `expected_response.response_code (step 2)` = `null`; expected: State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
11. **Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts** - open [TC-029614](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L191) and read the test name and objective, then open [TD-TC-029614.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029614.step2.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
12. **ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context** - open [TC-029695](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L250) and read the test name and objective, then open test case record [test_cases.jsonl line 250](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl#L250) → `spec_basis[1]`: actual `spec_basis[1]` = `p.400: "Product Code: N max 3"`; expected: Quote the text exactly as it appears on the page.

## Summary for BA

**12 defects in 9 of the 9 test cases; 5 of them are high priority.**

Raised in the BA defect log:

- Negative tests whose premise is not in ATL105 - the expected decline is not justified - 1 test case(s) (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11)).

Also found by the validator (high priority):

- Other negative tests that break a second rule besides the one under test - 4 test case(s) (also in 27-11 (3 test cases)).
- Totals Request does not match the transactions of the flow - 2 test case(s) (also in 27-11 (28 test cases)).
- The Terminal Identifier is a generated placeholder, yet the test cases are marked ready - 9 test case(s) (also in 27-11 (838 test cases)).
- Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) - 5 test case(s) (also in 27-11 (11 test cases)).

Medium and low priority: 'Different terminal' negative tests use a terminal BUYPASS does not know (1); Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (9); Totals Request device versions are generated placeholders (4); Totals: Authorization Only (AO) bucket after the flow (2); Expected Response Code not stated for a step, or several codes accepted (2); Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (1); ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (1).

The risk is misleading test results and coverage, not a demonstrated host defect: the requests must match the scenario each test claims, and nothing can run before the real client values are supplied.

## ATL105 v2026-5 compendium grounding

The validator quotes the ATL105 specification text of release 2026-4 (above). Every defect kind of this sheet is also linked to the rules of the BUYPASS ATL105 v2026-5 Reference Compendium (847 rules, recorded in `knowledge_base/atl105_knowledge.db`). **Basis** = the compendium rule states the requirement the defect checks; **related** = rules to read with the finding; **outside the compendium** = the requirement is in a chapter the compendium does not cover, so the 2026-4 text quoted above is the only basis. Each rule id below was checked against the knowledge base when this sheet was written.

| Defect id | Defect | Test cases in the run | Compendium basis (v2026-5) | Related rules | Outside the compendium |
|---|---|---:|---|---|---|
| D-09 | A negative test breaks more than the one rule it is meant to break | 74 | - | VARINFO-RULE-044, ELEM-A-RULE-112, CODE-RULE-033, ELEM-A-RULE-016 | - |
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | 12 | CODE-RULE-052, CODE-RULE-053, SEG-RULE-058, SEG-RULE-059 | SEG-RULE-057 | - |
| C-02 | Negative test premise contradicts ATL105 (the rule it claims to break does not exist) | 1 | - | SEG-RULE-061, SEG-RULE-043 | - |
| I-01 | Terminal Identifier is a generated placeholder | 252 | - | ELEM-A-RULE-111, ELEM-A-RULE-112, SEG-RULE-008 | - |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | 179 | - | SEG-RULE-007, SEG-RULE-012, VARINFO-RULE-013, VARINFO-RULE-044, VARINFO-RULE-098, VARINFO-RULE-059, SEG-RULE-116 | - |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | 21 | - | ELEM-A-RULE-112, CODE-RULE-033, VARINFO-RULE-084 | - |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | 96 | - | ELEM-A-RULE-090, ELEM-A-RULE-091, ELEM-A-RULE-092 | - |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | 253 | - | SEG-RULE-073, SEG-RULE-002 | - |
| I-05 | Totals Request device versions are generated placeholders | 32 | - | SEG-RULE-055, SEG-RULE-056 | - |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | 4 | - | CODE-RULE-053, SEG-RULE-058 | - |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | 4 | - | CODE-RULE-052 | - |
| Q-03 | Quote is not word-for-word | 17 | - | - | - |

Basis rules, word for word from the compendium:

- **CODE-RULE-052** (compendium p.292; spec p9-8): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8"
- **CODE-RULE-053** (compendium p.292; spec p9-8): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8"
- **SEG-RULE-058** (compendium p.39; spec p12-20): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)"
- **SEG-RULE-059** (compendium p.39; spec p12-20): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)"

### v2026-5 rule changes that touch this run

Segments sent by the run's requests: 100 (421), 105 (32), 111 (421). Appendix I tables sent in Segment 111: 003 (4), 005 (421), 006 (4), 007 (4), 009 (4), 012 (4), 014 (4), 018 (4), 028 (4), 029 (4), 030 (1), 031 (421), 032 (1), 041 (4), 042 (4), 055 (4), 060 (4), 082 (4).

6 rule(s) of these segments / tables are new or updated in v2026-5 - the AI review checks each one against the test data ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part A):

- **CODE-RULE-063** (compendium p.293; spec pAF-1, pI-88) [new in v2026-5]: "Incremental Auth (App AF): Seg 111 Table 082 Incremental Auth Data (Terminal Transaction Number, unique per terminal for each open IA) should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063). (new v2026-5) pAF-1, pI-88" - about segment 111
- **ELEM-B-RULE-140** (compendium p.215; spec p13-159) [new in v2026-5]: "Non-Fuel products in DS 102 (especially MasterCard Enhanced Fleet EMV) 243 identifies the Non-Fuel product measurement code; repeated for up to 10 Non-Fuel products; carried in Variable Information Data Segment (DS 111) Table ID 78, sub-table ID 14 (new v2026-5) p13-159" - about segment 111
- **VARINFO-RULE-195** (compendium p.263; spec pI-87–pI-88) [new in v2026-5]: "Discover Original/Estimated Auth and all subsequent txns (Incremental Auths, partial/full reversals, IA completions) → Table 082 Terminal Transaction Number (length 004) mandatory (new v2026-5) pI-87–pI-88" - about info table I-082
- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [new in v2026-5]: "Table 082 → TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes (new v2026-5) pI-88" - about info table I-082
- **VARINFO-RULE-197** (compendium p.263; spec pI-88) [new in v2026-5]: "Visa/MasterCard/Amex → Table 082 optional (highly encouraged with Table 063); absence not an error (new v2026-5) pI-88" - about info table I-082
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [new in v2026-5]: "Table 032 sub-table 11 → Reserved; not interpreted as Online Refund/Refund Authorization Indicator (new v2026-5) pI-27" - about info table I-032

Retired in v2026-5 and never used as a basis: VARINFO-RULE-063, VARINFO-RULE-160 (Online Refund - Table 032 sub-table 11 and Appendix X are Reserved).

## AI review (Copilot) - recorded in the ATL105 knowledge base

<!-- ATL105-KB:AI-REVIEW:BEGIN -->
Run key `bank_of_america_paypoint_debit:main:20261130-173021-ccbf35` - 17 result(s) recorded by the AI / SME review between 2026-11-30T18:10 and 2026-11-30T18:23: COMPLIANT 5 · REJECTED 5 · NEEDS_SME 4 · CONFIRMED 3. Every rule id and quote was checked against the ATL105 v2026-5 compendium when it was recorded (`add-finding` refuses anything else); corrected results are replaced by their correction.

| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | Rationale | By |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `065129ad` | **COMPLIANT** | TC-029388 | NONE | Segment 111 -> Table 082 | `Table 082 (absent)` | Table 082 on Incremental Authorization transaction types | CODE-RULE-063 | high | Worklist main A1: Opened TD-TC-029388.step1.purchase.json, TD-TC-029388.step2.reversal.json and its sidecar. The test case is a Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier (BR42_TS1_TC1), not an Incremental Authorization s | copilot |
| 2 | `a7dcd317` | **COMPLIANT** | TC-029388 | NONE | Segments 102/111 -> non-fuel product measurement | `No Segment 102 or Table 078` | Apply when non-fuel product data is carried | ELEM-B-RULE-140 | high | Worklist main A2: Opened TD-TC-029388.step1.purchase.json, TD-TC-029388.step2.reversal.json and its sidecar. The request has no product-code segment or Table 078; compliance is limited to the absence of this conditional payload - no fleet product payload was validated. | copilot |
| 3 | `0c69a2e6` | **COMPLIANT** | TC-029395 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 5410` | Table 082 with a 4-character Terminal Transaction Number | VARINFO-RULE-195 | high | Worklist main A3: Opened TD-TC-029395.json and its sidecar. The 'Decision table: Purchase/Capture with incremental = original' (BR42_TS1_TC8) request sends Table 082 with length 004 (5410, an awaited client value). The mandate is for Discover only; the Bank of America PayPoint Debit request carries  | copilot |
| 4 | `71a665f1` | **NEEDS_SME** | TC-029395 | NONE | Segment 111 -> Table 082 | `5410; awaiting_client_value` | Unique TTN per open original IA; retained across its series | VARINFO-RULE-196 | medium | Worklist main A4: Opened TD-TC-029395.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. | copilot |
| 5 | `702c1031` | **COMPLIANT** | TC-029395 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 5410` | Table 082 may be sent; the optionality statement covers Visa / MasterCard / Amex | VARINFO-RULE-197 | high | Worklist main A5: Opened TD-TC-029395.json and its sidecar. The rule makes Table 082 optional for Visa, MasterCard and Amex; the Bank of America PayPoint Debit request sends it anyway, so its presence cannot break the rule. | copilot |
| 6 | `55908022` | **COMPLIANT** | TC-029501 | NONE | Segment 111 -> Table 032 | `08001I` | Do not send or interpret sub-table 11 as a refund authorization indicator | VARINFO-RULE-167 | high | Worklist main A6: Opened TD-TC-029501.json and its sidecar; Table 032 carries sub-table(s) 08, not the reserved sub-table 11. | copilot |
| 7 | `9b6aea71` | **REJECTED** | TC-029390 | D-09 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0011 (card type 011)` | An Appendix E-2b financial card type of the debit card family (011 is listed as '011 Debit checking Debit'); not 020 Credit | - | high | Worklist main C1: Opened TD-TC-029390.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Bank of America PayPoint Debit test and Appendix E-2b lists 011 as a financial Prompt Code card type of the debit card family; the 'not 020' finding is a framework  | copilot |
| 8 | `c5bf58e7` | **CONFIRMED** | TC-029491 | D-01 (TOTALS_FLOW_MISMATCH) | Step 3 Segment 105 -> totals | `DB count 00001, amount 00000000, grand total 00000000` | count 00001, amount 00001500, grand total 00001500 for this flow | CODE-RULE-052 | high | Worklist main C2: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, bu | copilot |
| 9 | `d99ed5dd` | **REJECTED** | TC-029500 | C-02 (X_NEG_PREMISE) | Test objective (negative premise) | `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America PayPoint Debit card (transaction not su` | Keep the negative test: Mail/Phone Reversal is not a supported debit card transaction | - | high | Worklist main C3: Opened TD-TC-029500.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of Bank of America PayPoint Debit: the debit card list of supported transactions does not include Mail/Phone Reversal, so the negative premise is grounded. | copilot |
| 10 | `1d1ec7ed` | **REJECTED** | TC-029388 | D-11 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0011 (card type 011)` | An Appendix E-2b financial card type of the debit card family (011 is listed as '011 Debit checking Debit'); not 020 Credit | - | high | Worklist main C4: Opened TD-TC-029388.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Bank of America PayPoint Debit test and Appendix E-2b lists 011 as a financial Prompt Code card type of the debit card family; the 'not 020' finding is a framework  | copilot |
| 11 | `51687c18` | **REJECTED** | TC-029391 | C-07 (X_NEG_RANDOM_TERMINAL) | Step 2 Segment 100 -> TerminalIdentifier | `JX41894821002 (step 1 JX41894821001)` | A second terminal assigned and set up by BUYPASS for execution | - | high | Worklist main C5: Opened TD-TC-029391.step1.purchase.json, TD-TC-029391.step2.reversal.json and their sidecars. The different-terminal step deliberately uses a second generated Terminal Identifier (JX41894821002); the recorded BA/dev decision for C-07 classes this generated terminal as an environmen | copilot |
| 12 | `fdf47a62` | **NEEDS_SME** | TC-029388 | C-04 (EXPECTED_RESPONSE_OPEN) | Expected Response Code | `any of 0, 2` | An operation-specific Response Code oracle | - | medium | Worklist main C6: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-029388.step1.purchase. | copilot |
| 13 | `8b22be4e` | **NEEDS_SME** | TC-029491 | S-02 (TOTALS_AO_BUCKET) | Segment 105 -> AO bucket | `DB  ` | Clarify the AO bucket treatment after the flow | CODE-RULE-053 | medium | Worklist main C7: Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-029491.step1.aut | copilot |
| 14 | `837ca04a` | **NEEDS_SME** | TC-029614 | S-06 (TOTALS_NEGATIVE_NET) | Segment 105 -> totals | `count 00001, amount 00000000, grand total 00000000` | BUYPASS-confirmed encoding of a negative amount after the return | CODE-RULE-052 | medium | Worklist main C8: Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-029614.step1.return.json, TD-TC-029614.step2.totals.json. | copilot |
| 15 | `b5a38e4e` | **CONFIRMED** | TC-029388 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5560883614602423` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E1: Opened TD-TC-029388.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not  | copilot |
| 16 | `378fff2d` | **CONFIRMED** | TC-029390 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5567077457111807` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E2: Opened TD-TC-029390.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not  | copilot |
| 17 | `9fe97e79` | **REJECTED** | TC-029404 | D-11 (FIELD_105_13) | Step 2 Segment 105 -> CardLabel | `'DB'` | 'DB' (Section 9.2 category of this flow), as sent | - | high | Additional review of easy-read card P6 (FIELD_105_13, not in the worklist): opened TD-TC-029404.step1.purchase.json, TD-TC-029404.step2.totals.json. The totals request (line 20) uses the 'DB' category and debit card transactions, which Section 9.2 groups under 'DB'. The validator expects the CC buck | copilot |

Quoted compendium text (word for word, with the source it was verified in):

- **CODE-RULE-063** (compendium p.293; spec pAF-1, pI-88) [result 1]: "should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063)"
- **ELEM-B-RULE-140** (compendium p.215; spec p13-159) [result 2]: "carried in Variable Information Data Segment (DS 111) Table ID 78, sub-table ID 14"
- **VARINFO-RULE-195** (compendium p.263; spec pI-87–pI-88) [result 3]: "Table 082 Terminal Transaction Number (length 004) mandatory"
- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [result 4]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes"
- **VARINFO-RULE-197** (compendium p.263; spec pI-88) [result 5]: "Table 082 optional (highly encouraged with Table 063); absence not an error"
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [result 6]: "Table 032 sub-table 11 → Reserved"
- **compendium p.274** [result 7]: "011 Debit checking Debit"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 8]: "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount"
- **ATL105 2026-3, PDF p.95** [result 9]: "The following point-of-sale transactions are supported for debit card processing:"
- **compendium p.274** [result 10]: "011 Debit checking Debit"
- **CODE-RULE-053** (compendium p.292; spec p9-8) [result 13]: "Grand total excludes AO, SV1, SV3, SV4, HD"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 14]: "Merchandise Return +count/−amount"
- **ATL105 2026-3, PDF p.69** [result 17]: "DB Debit"
<!-- ATL105-KB:AI-REVIEW:END -->

<a id="appendix"></a>

## Appendix - run files checked, documents and how this sheet was produced

The run's `MANIFEST.json` lists 978 files with their SHA-256; 978 of them are in the folder. Files these test cases use:

| File | SHA-256 | Same as MANIFEST.json |
|---|---|---|
| [test_cases/test_cases.jsonl](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl) | `dbce4467031d8f4e…` | yes |
| [test_data/TD-TC-029390.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step1.purchase.json) | `3b9a7231bf2926f5…` | yes |
| [test_data/TD-TC-029390.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029390.step2.reversal.json) | `c1ad229e09097481…` | yes |
| [test_data/TD-TC-029695.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029695.json) | `1d1a5fe0a0bd1a61…` | yes |
| [test_data/TD-TC-029491.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step1.auth-only.json) | `d8aeb4306c3e5fd1…` | yes |
| [test_data/TD-TC-029491.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step2.completion.json) | `e278a8eb87c5a454…` | yes |
| [test_data/TD-TC-029491.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029491.step3.totals.json) | `deb3e4976f79b469…` | yes |
| [test_data/TD-TC-029530.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step1.auth-only.json) | `258d1abdadc4d989…` | yes |
| [test_data/TD-TC-029530.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step2.completion.json) | `f09e2cb2f8eb9471…` | yes |
| [test_data/TD-TC-029530.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029530.step3.totals.json) | `299edd292d68b3d8…` | yes |
| [test_data/TD-TC-029500.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029500.json) | `75772780848b9481…` | yes |
| [test_data/TD-TC-029388.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029388.step1.purchase.json) | `912ce2f1bfca33f6…` | yes |
| [test_data/TD-TC-029388.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029388.step2.reversal.json) | `ffe32bed45bcbc26…` | yes |
| [test_data/TD-TC-029404.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029404.step1.purchase.json) | `89f178d369ed499f…` | yes |
| [test_data/TD-TC-029404.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029404.step2.totals.json) | `47500c49642206ca…` | yes |
| [test_data/TD-TC-029391.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029391.step1.purchase.json) | `f1e4aa21e26f0122…` | yes |
| [test_data/TD-TC-029391.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029391.step2.reversal.json) | `10dddeeff64b9df5…` | yes |
| [test_data/TD-TC-029614.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029614.step1.return.json) | `e739a2b0a0524155…` | yes |
| [test_data/TD-TC-029614.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_paypoint_debit/test_data/TD-TC-029614.step2.totals.json) | `ad7c62ef3726b6c2…` | yes |

The other 435 test data files of the run were read as well, for the checks across test cases (Sequence Number per terminal, identical requests).

| Document | What it is |
|---|---|
| [Result_MD_Folder/ATL105-TD-Validation-Summary.md](Result_MD_Folder/ATL105-TD-Validation-Summary.md) | Summary: every finding with the ATL105 section, PDF page, printed page and exact text, how to check it by hand and the fix |
| [Result_MD_Folder/TC-029390.md](Result_MD_Folder/TC-029390.md) | BR42_TS1_TC3: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-029695.md](Result_MD_Folder/TC-029695.md) | BR42_TS13_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-029491.md](Result_MD_Folder/TC-029491.md) | BR42_TS5_TC26: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-029530.md](Result_MD_Folder/TC-029530.md) | BR42_TS6_TC24: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-029500.md](Result_MD_Folder/TC-029500.md) | BR42_TS5_TC33: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-029388.md](Result_MD_Folder/TC-029388.md) | BR42_TS1_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-029404.md](Result_MD_Folder/TC-029404.md) | BR42_TS1_TC17: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-029391.md](Result_MD_Folder/TC-029391.md) | BR42_TS1_TC4: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-029614.md](Result_MD_Folder/TC-029614.md) | BR42_TS9_TC8: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Manual Validation/TC-029390-Manual-Validation.md](Manual%20Validation/TC-029390-Manual-Validation.md) | BR42_TS1_TC3: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-029695-Manual-Validation.md](Manual%20Validation/TC-029695-Manual-Validation.md) | BR42_TS13_TC1: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-029500-Manual-Validation.md](Manual%20Validation/TC-029500-Manual-Validation.md) | BR42_TS5_TC33: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-029388-Manual-Validation.md](Manual%20Validation/TC-029388-Manual-Validation.md) | BR42_TS1_TC1: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-029391-Manual-Validation.md](Manual%20Validation/TC-029391-Manual-Validation.md) | BR42_TS1_TC4: step-by-step manual validation guide with the ATL105 extracts |

Produced with (from `core-auth-ai-validation-framework/regression-artifact-validator`): `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\bank_of_america_paypoint_debit --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\bank_of_america_paypoint_debit" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc`. The validator ran on all 253 test cases of the run; this sheet covers the test cases above.

