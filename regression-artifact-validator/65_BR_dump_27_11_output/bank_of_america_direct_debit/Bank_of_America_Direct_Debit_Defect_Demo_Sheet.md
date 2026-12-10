# Bank of America Direct Debit run 65BR-27-11: defect demo sheet for the BA review

> <!-- ATL105-KB:EASY-READ --> **Easier to read:** [Bank_of_America_Direct_Debit_Defect_Sheet_Easy_Read.md](Bank_of_America_Direct_Debit_Defect_Sheet_Easy_Read.md) lists only the defects, each with one example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 2026-3 PDF page to check it by hand. This sheet keeps the full technical detail.

## Purpose and scope

This sheet validates the AI-generated run `bank_of_america_direct_debit` (main run, 253 test cases) with the ATL105 validator and the ATL105 v2026-5 knowledge base. It shows what changed since the previous recorded run, every defect the validator finds with all affected test cases, and the actual and expected test data of representative test cases. Every finding was produced by the ATL105 validator from the test case definitions and their test data files, every ATL105 text quoted here was found word for word on its PDF page, and every compendium rule cited was checked against the knowledge base.

| Item | Value |
|---|---|
| Run | [bank_of_america_direct_debit](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/) - MasterCard Credit run of 27 Nov 2026, build `atl105-full-generated-662dd59373` (only this run was used; its files were checked against the run's own MANIFEST.json - see the appendix) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf` |
| Test cases | [TC-030628](#tc-030628), [TC-030933](#tc-030933), [TC-030729](#tc-030729), [TC-030768](#tc-030768), [TC-030738](#tc-030738), [TC-030626](#tc-030626), [TC-030642](#tc-030642), [TC-030629](#tc-030629), [TC-030852](#tc-030852) |
| AI result | FAIL 9 |
| Readiness | 9 `pending_sme` |

- **TC** = test case: what the test says it will exercise (`test_cases.jsonl`, one test case per line).
- **TD** = test data: the request prepared for transmission to the host (`test_data/TD-TC-....json`).
- **DS** = data segment (Segment 100, 111, ...); **on the wire** = actually included in the transmitted request.
- **Element** = ATL105 data element (Chapter 13); **Table** = Variable Information table in Segment 111 (Appendix I).
- **FAIL** = must be fixed; **BLOCKED** = cannot run until a client or run-time value is supplied; **REVIEW** = to correct or to confirm with BUYPASS.

These are composition defects in the delivered test cases and test data, found by reading them against ATL105 - not observed production failures. No host transactions were executed for this review.

## What changed since the 27-11 run

The same validator (same ATL105 rules) was run on the 27-11 run (`mastercard_Credit_27_11_24`, 839 test cases, 1,440 test data files: FAIL 34 · BLOCKED 804 · REVIEW 1) and on this run (253 test cases, 453 test data files: FAIL 253), so the counts below can be compared. Both runs are recorded in the ATL105 knowledge base (run keys `mastercard_Credit_27_11_24:main:20261127-171107-62a3bc` and `bank_of_america_direct_debit:main:20261130-173109-f20cf6`). A regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.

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

[TC-030628](#tc-030628), [TC-030629](#tc-030629), [TC-030630](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L5), [TC-030631](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L6), [TC-030632](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L7), [TC-030636](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L11), [TC-030637](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L12), [TC-030646](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L19), [TC-030647](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L20), [TC-030648](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L21), [TC-030649](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L22), [TC-030650](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L23), [TC-030654](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L27), [TC-030655](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L28), [TC-030664](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L35), [TC-030665](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L36), [TC-030666](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L37), [TC-030667](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L38), [TC-030668](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L39), [TC-030672](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L43), [TC-030673](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L44), [TC-030682](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L51), [TC-030683](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L52), [TC-030684](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L53), [TC-030685](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L54), [TC-030686](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L55), [TC-030690](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L59), [TC-030691](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L60), [TC-030715](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L78), [TC-030716](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L79), [TC-030717](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L80), [TC-030718](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L81), [TC-030727](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L89), [TC-030731](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L93), [TC-030738](#tc-030738), [TC-030754](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L110), [TC-030755](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L111), [TC-030756](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L112), [TC-030757](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L113), [TC-030766](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L121), [TC-030770](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L125), [TC-030789](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L138), [TC-030790](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L139), [TC-030791](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L140), [TC-030792](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L141), [TC-030801](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L149), [TC-030805](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L153), [TC-030824](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L166), [TC-030825](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L167), [TC-030826](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L168), [TC-030827](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L169), [TC-030836](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L177), [TC-030840](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L181), [TC-030847](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L186), [TC-030848](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L187), [TC-030850](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L189), [TC-030856](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L193), [TC-030857](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L194), [TC-030859](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L196), [TC-030865](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L200), [TC-030866](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L201), [TC-030868](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L203), [TC-030874](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L207), [TC-030875](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L208), [TC-030877](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L210), [TC-030907](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L230), [TC-030909](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L232), [TC-030911](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L234), [TC-030913](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L236), [TC-030932](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L249), [TC-030933](#tc-030933), [TC-030934](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L251), [TC-030936](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L252), [TC-030938](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L253)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-030628](#tc-030628) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L3)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-030628.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step1.purchase.json), [TD-TC-030628.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step2.reversal.json) |
| [TC-030933](#tc-030933) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L250)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Product Code sent empty → declined | Required field Product Code sent empty | [TD-TC-030933.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030933.json) |
| [TC-030738](#tc-030738) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L98)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America Direct Debit card (transaction not supported) -> declined | [TD-TC-030738.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030738.json) |
| [TC-030629](#tc-030629) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L4)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-030629.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030629.step1.purchase.json), [TD-TC-030629.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030629.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-030628 | 1 | [TD-TC-030628.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-030628 | 2 | [TD-TC-030628.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8011` | Prompt Code is not valid |
| TC-030933 | 1 | [TD-TC-030933.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030933.json#L10) → `Standard Message Data Segment → PromptCode` | `E011` | Prompt Code is not valid |
| TC-030933 | 1 | [TD-TC-030933.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030933.json#L27) → `Variable Information Data Segment → VariableInformationSection[0]` | `021` | Table 005 value is not valid |
| TC-030738 | 1 | [TD-TC-030738.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030738.json#L10) → `Standard Message Data Segment → PromptCode` | `C011` | Prompt Code is not valid |
| TC-030629 | 1 | [TD-TC-030629.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030629.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-030629 | 2 | [TD-TC-030629.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030629.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8011` | Prompt Code is not valid |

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

**Test data excerpt - [TC-030628](#tc-030628), step 1, `TD-TC-030628.step1.purchase.json` (selected fields, actual then expected):**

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

[TC-030729](#tc-030729), [TC-030730](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L92), [TC-030768](#tc-030768), [TC-030769](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L124), [TC-030803](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L151), [TC-030804](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L152), [TC-030838](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L179), [TC-030839](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L180), [TC-030851](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L190), [TC-030860](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L197), [TC-030869](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L204), [TC-030878](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L211)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-030729](#tc-030729) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L91)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-030729.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step1.auth-only.json), [TD-TC-030729.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step2.completion.json), [TD-TC-030729.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step3.totals.json) |
| [TC-030768](#tc-030768) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L123)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-030768.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step1.auth-only.json), [TD-TC-030768.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step2.completion.json), [TD-TC-030768.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-030729 | 3 | [TD-TC-030729.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-030768 | 3 | [TD-TC-030768.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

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

**Test data excerpt - [TC-030729](#tc-030729), step 3, `TD-TC-030729.step3.totals.json` (selected fields, actual then expected):**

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

[TC-030738](#tc-030738)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-030738](#tc-030738) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L98)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America Direct Debit card (transaction not supported) -> declined | [TD-TC-030738.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030738.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-030738 | - | test case record [test_cases.jsonl line 98](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L98) → `test_objective` | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America Direct Debit card (transaction not supported) -> declined`; expected Response Code `1` | The rule this negative test claims to break is not in ATL105 |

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

**Test data excerpt - [TC-030738](#tc-030738), step 1, `TD-TC-030738.json` (selected fields, actual then expected):**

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

[TC-030626](#tc-030626), [TC-030627](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L2), [TC-030628](#tc-030628), [TC-030629](#tc-030629), [TC-030630](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L5), [TC-030631](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L6), [TC-030632](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L7), [TC-030633](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L8), [TC-030634](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L9), [TC-030635](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L10), [TC-030636](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L11), [TC-030637](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L12), [TC-030638](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L13), [TC-030639](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L14), [TC-030640](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L15), [TC-030641](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L16), [TC-030642](#tc-030642), [TC-030645](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L18), [TC-030646](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L19), [TC-030647](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L20), [TC-030648](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L21), [TC-030649](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L22), [TC-030650](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L23), [TC-030651](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L24), [TC-030652](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L25), [TC-030653](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L26), [TC-030654](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L27), [TC-030655](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L28), [TC-030656](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L29), [TC-030657](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L30), [TC-030658](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L31), [TC-030659](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L32), [TC-030660](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L33), [TC-030663](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L34), [TC-030664](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L35), [TC-030665](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L36), [TC-030666](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L37), [TC-030667](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L38), [TC-030668](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L39), [TC-030669](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L40), [TC-030670](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L41), [TC-030671](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L42), [TC-030672](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L43), [TC-030673](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L44), [TC-030674](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L45), [TC-030675](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L46), [TC-030676](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L47), [TC-030677](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L48), [TC-030678](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L49), [TC-030681](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L50), [TC-030682](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L51), [TC-030683](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L52), [TC-030684](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L53), [TC-030685](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L54), [TC-030686](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L55), [TC-030687](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L56), [TC-030688](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L57), [TC-030689](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L58), [TC-030690](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L59), [TC-030691](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L60), [TC-030692](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L61), [TC-030693](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L62), [TC-030694](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L63), [TC-030695](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L64), [TC-030696](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L65), [TC-030699](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L66), [TC-030700](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L67), [TC-030701](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L68), [TC-030703](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L69), [TC-030704](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L70), [TC-030705](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L71), [TC-030706](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L72), [TC-030707](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L73), [TC-030709](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L74), [TC-030710](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L75), [TC-030711](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L76), [TC-030712](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L77), [TC-030715](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L78), [TC-030716](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L79), [TC-030717](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L80), [TC-030718](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L81), [TC-030719](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L82), [TC-030721](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L83), [TC-030722](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L84), [TC-030723](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L85), [TC-030724](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L86), [TC-030725](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L87), [TC-030726](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L88), [TC-030727](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L89), [TC-030728](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L90), [TC-030729](#tc-030729), [TC-030730](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L92), [TC-030731](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L93), [TC-030732](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L94), [TC-030733](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L95), [TC-030736](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L96), [TC-030737](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L97), [TC-030738](#tc-030738), [TC-030739](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L99), [TC-030740](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L100), [TC-030742](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L101), [TC-030743](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L102), [TC-030744](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L103), [TC-030745](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L104), [TC-030746](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L105), [TC-030748](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L106), [TC-030749](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L107), [TC-030750](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L108), [TC-030751](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L109), [TC-030754](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L110), [TC-030755](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L111), [TC-030756](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L112), [TC-030757](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L113), [TC-030758](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L114), [TC-030760](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L115), [TC-030761](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L116), [TC-030762](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L117), [TC-030763](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L118), [TC-030764](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L119), [TC-030765](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L120), [TC-030766](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L121), [TC-030767](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L122), [TC-030768](#tc-030768), [TC-030769](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L124), [TC-030770](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L125), [TC-030771](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L126), [TC-030772](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L127), [TC-030775](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L128), [TC-030777](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L129), [TC-030778](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L130), [TC-030779](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L131), [TC-030780](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L132), [TC-030781](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L133), [TC-030783](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L134), [TC-030784](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L135), [TC-030785](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L136), [TC-030786](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L137), [TC-030789](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L138), [TC-030790](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L139), [TC-030791](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L140), [TC-030792](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L141), [TC-030793](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L142), [TC-030795](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L143), [TC-030796](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L144), [TC-030797](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L145), [TC-030798](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L146), [TC-030799](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L147), [TC-030800](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L148), [TC-030801](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L149), [TC-030802](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L150), [TC-030803](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L151), [TC-030804](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L152), [TC-030805](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L153), [TC-030806](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L154), [TC-030807](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L155), [TC-030810](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L156), [TC-030812](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L157), [TC-030813](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L158), [TC-030814](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L159), [TC-030815](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L160), [TC-030816](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L161), [TC-030818](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L162), [TC-030819](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L163), [TC-030820](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L164), [TC-030821](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L165), [TC-030824](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L166), [TC-030825](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L167), [TC-030826](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L168), [TC-030827](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L169), [TC-030828](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L170), [TC-030830](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L171), [TC-030831](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L172), [TC-030832](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L173), [TC-030833](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L174), [TC-030834](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L175), [TC-030835](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L176), [TC-030836](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L177), [TC-030837](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L178), [TC-030838](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L179), [TC-030839](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L180), [TC-030840](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L181), [TC-030841](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L182), [TC-030842](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L183), [TC-030845](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L184), [TC-030846](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L185), [TC-030847](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L186), [TC-030848](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L187), [TC-030849](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L188), [TC-030850](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L189), [TC-030851](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L190), [TC-030852](#tc-030852), [TC-030855](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L192), [TC-030856](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L193), [TC-030857](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L194), [TC-030858](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L195), [TC-030859](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L196), [TC-030860](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L197), [TC-030861](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L198), [TC-030864](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L199), [TC-030865](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L200), [TC-030866](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L201), [TC-030867](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L202), [TC-030868](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L203), [TC-030869](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L204), [TC-030870](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L205), [TC-030873](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L206), [TC-030874](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L207), [TC-030875](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L208), [TC-030876](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L209), [TC-030877](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L210), [TC-030878](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L211), [TC-030879](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L212), [TC-030882](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L213), [TC-030883](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L214), [TC-030886](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L215), [TC-030887](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L216), [TC-030890](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L217), [TC-030891](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L218), [TC-030894](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L219), [TC-030895](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L220), [TC-030898](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L221), [TC-030899](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L222), [TC-030900](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L223), [TC-030901](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L224), [TC-030902](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L225), [TC-030903](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L226), [TC-030904](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L227), [TC-030905](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L228), [TC-030906](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L229), [TC-030907](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L230), [TC-030908](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L231), [TC-030909](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L232), [TC-030910](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L233), [TC-030911](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L234), [TC-030912](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L235), [TC-030913](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L236), [TC-030914](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L237), [TC-030916](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L238), [TC-030918](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L239), [TC-030920](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L240), [TC-030922](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L241), [TC-030923](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L242), [TC-030924](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L243), [TC-030925](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L244), [TC-030926](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L245), [TC-030927](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L246), [TC-030928](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L247), [TC-030929](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L248), [TC-030932](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L249), [TC-030933](#tc-030933) and 2 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-030628](#tc-030628) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L3)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-030628.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step1.purchase.json), [TD-TC-030628.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step2.reversal.json) |
| [TC-030933](#tc-030933) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L250)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Product Code sent empty → declined | Required field Product Code sent empty | [TD-TC-030933.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030933.json) |
| [TC-030729](#tc-030729) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L91)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-030729.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step1.auth-only.json), [TD-TC-030729.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step2.completion.json), [TD-TC-030729.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step3.totals.json) |
| [TC-030768](#tc-030768) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L123)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-030768.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step1.auth-only.json), [TD-TC-030768.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step2.completion.json), [TD-TC-030768.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step3.totals.json) |
| [TC-030738](#tc-030738) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L98)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America Direct Debit card (transaction not supported) -> declined | [TD-TC-030738.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030738.json) |
| [TC-030626](#tc-030626) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-030626.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030626.step1.purchase.json), [TD-TC-030626.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030626.step2.reversal.json) |
| [TC-030642](#tc-030642) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L17)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-030642.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030642.step1.purchase.json), [TD-TC-030642.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030642.step2.totals.json) |
| [TC-030629](#tc-030629) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L4)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-030629.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030629.step1.purchase.json), [TD-TC-030629.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030629.step2.reversal.json) |
| [TC-030852](#tc-030852) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L191)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-030852.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030852.step1.return.json), [TD-TC-030852.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030852.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-030628 | - | [TD-TC-030628.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step1.purchase.json#L9), [TD-TC-030628.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-030933 | - | [TD-TC-030933.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030933.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-030729 | - | [TD-TC-030729.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step1.auth-only.json#L9), [TD-TC-030729.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-030768 | - | [TD-TC-030768.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step1.auth-only.json#L9), [TD-TC-030768.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-030738 | - | [TD-TC-030738.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030738.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-030626 | - | [TD-TC-030626.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030626.step1.purchase.json#L9), [TD-TC-030626.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030626.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-030642 | - | [TD-TC-030642.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030642.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-030629 | - | [TD-TC-030629.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030629.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-030852 | - | [TD-TC-030852.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030852.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |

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

**Test data excerpt - [TC-030628](#tc-030628), step 1, `TD-TC-030628.step1.purchase.json` (selected fields, actual then expected):**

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

[TC-030626](#tc-030626), [TC-030627](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L2), [TC-030633](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L8), [TC-030634](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L9), [TC-030635](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L10), [TC-030638](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L13), [TC-030639](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L14), [TC-030640](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L15), [TC-030641](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L16), [TC-030642](#tc-030642), [TC-030645](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L18), [TC-030651](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L24), [TC-030652](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L25), [TC-030653](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L26), [TC-030656](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L29), [TC-030657](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L30), [TC-030658](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L31), [TC-030659](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L32), [TC-030660](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L33), [TC-030663](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L34), [TC-030669](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L40), [TC-030670](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L41), [TC-030671](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L42), [TC-030674](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L45), [TC-030675](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L46), [TC-030676](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L47), [TC-030677](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L48), [TC-030678](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L49), [TC-030681](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L50), [TC-030687](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L56), [TC-030688](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L57), [TC-030689](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L58), [TC-030692](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L61), [TC-030693](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L62), [TC-030694](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L63), [TC-030695](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L64), [TC-030696](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L65), [TC-030699](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L66), [TC-030700](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L67), [TC-030701](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L68), [TC-030703](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L69), [TC-030704](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L70), [TC-030705](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L71), [TC-030706](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L72), [TC-030707](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L73), [TC-030709](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L74), [TC-030710](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L75), [TC-030711](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L76), [TC-030712](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L77), [TC-030719](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L82), [TC-030721](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L83), [TC-030722](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L84), [TC-030723](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L85), [TC-030724](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L86), [TC-030725](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L87), [TC-030726](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L88), [TC-030728](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L90), [TC-030729](#tc-030729), [TC-030730](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L92), [TC-030732](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L94), [TC-030733](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L95), [TC-030736](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L96), [TC-030737](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L97), [TC-030739](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L99), [TC-030740](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L100), [TC-030742](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L101), [TC-030743](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L102), [TC-030744](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L103), [TC-030745](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L104), [TC-030746](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L105), [TC-030748](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L106), [TC-030749](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L107), [TC-030750](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L108), [TC-030751](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L109), [TC-030758](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L114), [TC-030760](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L115), [TC-030761](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L116), [TC-030762](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L117), [TC-030763](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L118), [TC-030764](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L119), [TC-030765](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L120), [TC-030767](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L122), [TC-030768](#tc-030768), [TC-030769](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L124), [TC-030771](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L126), [TC-030772](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L127), [TC-030775](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L128), [TC-030777](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L129), [TC-030778](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L130), [TC-030779](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L131), [TC-030780](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L132), [TC-030781](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L133), [TC-030783](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L134), [TC-030784](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L135), [TC-030785](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L136), [TC-030786](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L137), [TC-030793](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L142), [TC-030795](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L143), [TC-030796](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L144), [TC-030797](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L145), [TC-030798](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L146), [TC-030799](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L147), [TC-030800](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L148), [TC-030802](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L150), [TC-030803](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L151), [TC-030804](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L152), [TC-030806](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L154), [TC-030807](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L155), [TC-030810](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L156), [TC-030812](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L157), [TC-030813](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L158), [TC-030814](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L159), [TC-030815](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L160), [TC-030816](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L161), [TC-030818](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L162), [TC-030819](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L163), [TC-030820](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L164), [TC-030821](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L165), [TC-030828](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L170), [TC-030830](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L171), [TC-030831](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L172), [TC-030832](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L173), [TC-030833](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L174), [TC-030834](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L175), [TC-030835](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L176), [TC-030837](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L178), [TC-030838](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L179), [TC-030839](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L180), [TC-030841](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L182), [TC-030842](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L183), [TC-030845](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L184), [TC-030846](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L185), [TC-030849](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L188), [TC-030851](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L190), [TC-030852](#tc-030852), [TC-030855](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L192), [TC-030858](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L195), [TC-030860](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L197), [TC-030861](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L198), [TC-030864](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L199), [TC-030867](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L202), [TC-030869](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L204), [TC-030870](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L205), [TC-030873](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L206), [TC-030876](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L209), [TC-030878](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L211), [TC-030879](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L212), [TC-030882](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L213), [TC-030883](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L214), [TC-030886](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L215), [TC-030887](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L216), [TC-030890](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L217), [TC-030891](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L218), [TC-030894](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L219), [TC-030895](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L220), [TC-030898](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L221), [TC-030899](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L222), [TC-030900](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L223), [TC-030901](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L224), [TC-030902](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L225), [TC-030903](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L226), [TC-030904](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L227), [TC-030905](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L228), [TC-030906](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L229), [TC-030908](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L231), [TC-030910](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L233), [TC-030912](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L235), [TC-030914](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L237), [TC-030916](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L238), [TC-030918](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L239), [TC-030920](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L240), [TC-030922](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L241), [TC-030923](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L242), [TC-030924](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L243), [TC-030925](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L244), [TC-030926](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L245), [TC-030927](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L246), [TC-030928](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L247), [TC-030929](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L248)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-030729](#tc-030729) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L91)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-030729.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step1.auth-only.json), [TD-TC-030729.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step2.completion.json), [TD-TC-030729.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step3.totals.json) |
| [TC-030768](#tc-030768) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L123)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-030768.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step1.auth-only.json), [TD-TC-030768.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step2.completion.json), [TD-TC-030768.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step3.totals.json) |
| [TC-030626](#tc-030626) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-030626.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030626.step1.purchase.json), [TD-TC-030626.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030626.step2.reversal.json) |
| [TC-030642](#tc-030642) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L17)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-030642.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030642.step1.purchase.json), [TD-TC-030642.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030642.step2.totals.json) |
| [TC-030852](#tc-030852) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L191)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-030852.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030852.step1.return.json), [TD-TC-030852.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030852.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-030729 | 1 | [TD-TC-030729.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3011` | Prompt Code is not valid |
| TC-030729 | 2 | [TD-TC-030729.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-030729 | 3 | [TD-TC-030729.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | `DB  ` | Card Label (Totals) is not valid |
| TC-030768 | 1 | [TD-TC-030768.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3011` | Prompt Code is not valid |
| TC-030768 | 2 | [TD-TC-030768.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-030768 | 3 | [TD-TC-030768.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | `DB  ` | Card Label (Totals) is not valid |
| TC-030626 | 1 | [TD-TC-030626.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030626.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-030626 | 2 | [TD-TC-030626.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030626.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8011` | Prompt Code is not valid |
| TC-030642 | 1 | [TD-TC-030642.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030642.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-030642 | 2 | [TD-TC-030642.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030642.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `DB  ` | Card Label (Totals) is not valid |
| TC-030852 | 1 | [TD-TC-030852.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030852.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | `7011` | Prompt Code is not valid |
| TC-030852 | 2 | [TD-TC-030852.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030852.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `DB  ` | Card Label (Totals) is not valid |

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

**Test data excerpt - [TC-030729](#tc-030729), step 1, `TD-TC-030729.step1.auth-only.json` (selected fields, actual then expected):**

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

[TC-030629](#tc-030629), [TC-030632](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L7), [TC-030647](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L20), [TC-030650](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L23), [TC-030665](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L36), [TC-030668](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L39), [TC-030683](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L52), [TC-030686](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L55), [TC-030716](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L79), [TC-030718](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L81), [TC-030755](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L111), [TC-030757](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L113), [TC-030790](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L139), [TC-030792](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L141), [TC-030825](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L167), [TC-030827](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L169), [TC-030848](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L187), [TC-030857](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L194), [TC-030866](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L201), [TC-030875](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L208), [TC-030934](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L251)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-030629](#tc-030629) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L4)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-030629.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030629.step1.purchase.json), [TD-TC-030629.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030629.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-030629 | 2 | [TD-TC-030629.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030629.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821002` | The 'different terminal' is a generated value not set up at BUYPASS |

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

**Test data excerpt - [TC-030629](#tc-030629), step 2, `TD-TC-030629.step2.reversal.json` (selected fields, actual then expected):**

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

[TC-030626](#tc-030626), [TC-030627](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L2), [TC-030628](#tc-030628), [TC-030629](#tc-030629), [TC-030630](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L5), [TC-030631](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L6), [TC-030632](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L7), [TC-030633](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L8), [TC-030634](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L9), [TC-030635](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L10), [TC-030636](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L11), [TC-030637](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L12), [TC-030638](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L13), [TC-030639](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L14), [TC-030640](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L15), [TC-030641](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L16), [TC-030642](#tc-030642), [TC-030645](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L18), [TC-030646](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L19), [TC-030647](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L20), [TC-030648](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L21), [TC-030649](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L22), [TC-030650](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L23), [TC-030651](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L24), [TC-030652](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L25), [TC-030653](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L26), [TC-030654](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L27), [TC-030655](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L28), [TC-030656](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L29), [TC-030657](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L30), [TC-030658](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L31), [TC-030659](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L32), [TC-030660](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L33), [TC-030663](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L34), [TC-030664](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L35), [TC-030665](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L36), [TC-030666](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L37), [TC-030667](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L38), [TC-030668](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L39), [TC-030669](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L40), [TC-030670](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L41), [TC-030671](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L42), [TC-030672](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L43), [TC-030673](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L44), [TC-030674](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L45), [TC-030675](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L46), [TC-030676](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L47), [TC-030677](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L48), [TC-030678](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L49), [TC-030681](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L50), [TC-030682](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L51), [TC-030683](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L52), [TC-030684](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L53), [TC-030685](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L54), [TC-030686](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L55), [TC-030687](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L56), [TC-030688](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L57), [TC-030689](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L58), [TC-030690](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L59), [TC-030691](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L60), [TC-030692](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L61), [TC-030693](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L62), [TC-030694](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L63), [TC-030695](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L64), [TC-030696](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L65), [TC-030699](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L66), [TC-030700](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L67), [TC-030701](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L68), [TC-030703](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L69), [TC-030704](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L70), [TC-030705](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L71), [TC-030706](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L72), [TC-030707](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L73), [TC-030709](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L74), [TC-030710](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L75), [TC-030711](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L76), [TC-030712](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L77), [TC-030715](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L78), [TC-030716](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L79), [TC-030717](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L80), [TC-030718](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L81), [TC-030719](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L82), [TC-030721](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L83), [TC-030722](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L84), [TC-030723](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L85), [TC-030724](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L86), [TC-030725](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L87), [TC-030726](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L88), [TC-030727](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L89), [TC-030728](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L90), [TC-030729](#tc-030729), [TC-030730](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L92), [TC-030731](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L93), [TC-030732](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L94), [TC-030733](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L95), [TC-030736](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L96), [TC-030737](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L97), [TC-030738](#tc-030738), [TC-030739](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L99), [TC-030740](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L100), [TC-030742](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L101), [TC-030743](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L102), [TC-030744](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L103), [TC-030745](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L104), [TC-030746](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L105), [TC-030748](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L106), [TC-030749](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L107), [TC-030750](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L108), [TC-030751](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L109), [TC-030754](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L110), [TC-030755](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L111), [TC-030756](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L112), [TC-030757](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L113), [TC-030758](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L114), [TC-030760](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L115), [TC-030761](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L116), [TC-030762](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L117), [TC-030763](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L118), [TC-030764](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L119), [TC-030765](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L120), [TC-030766](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L121), [TC-030767](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L122), [TC-030768](#tc-030768), [TC-030769](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L124), [TC-030770](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L125), [TC-030771](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L126), [TC-030772](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L127), [TC-030775](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L128), [TC-030777](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L129), [TC-030778](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L130), [TC-030779](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L131), [TC-030780](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L132), [TC-030781](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L133), [TC-030783](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L134), [TC-030784](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L135), [TC-030785](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L136), [TC-030786](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L137), [TC-030789](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L138), [TC-030790](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L139), [TC-030791](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L140), [TC-030792](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L141), [TC-030793](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L142), [TC-030795](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L143), [TC-030796](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L144), [TC-030797](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L145), [TC-030798](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L146), [TC-030799](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L147), [TC-030800](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L148), [TC-030801](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L149), [TC-030802](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L150), [TC-030803](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L151), [TC-030804](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L152), [TC-030805](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L153), [TC-030806](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L154), [TC-030807](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L155), [TC-030810](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L156), [TC-030812](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L157), [TC-030813](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L158), [TC-030814](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L159), [TC-030815](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L160), [TC-030816](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L161), [TC-030818](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L162), [TC-030819](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L163), [TC-030820](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L164), [TC-030821](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L165), [TC-030824](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L166), [TC-030825](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L167), [TC-030826](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L168), [TC-030827](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L169), [TC-030828](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L170), [TC-030830](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L171), [TC-030831](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L172), [TC-030832](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L173), [TC-030833](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L174), [TC-030834](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L175), [TC-030835](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L176), [TC-030836](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L177), [TC-030837](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L178), [TC-030838](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L179), [TC-030839](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L180), [TC-030840](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L181), [TC-030841](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L182), [TC-030842](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L183), [TC-030845](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L184), [TC-030846](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L185), [TC-030847](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L186), [TC-030848](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L187), [TC-030849](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L188), [TC-030850](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L189), [TC-030851](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L190), [TC-030852](#tc-030852), [TC-030855](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L192), [TC-030856](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L193), [TC-030857](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L194), [TC-030858](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L195), [TC-030859](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L196), [TC-030860](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L197), [TC-030861](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L198), [TC-030864](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L199), [TC-030865](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L200), [TC-030866](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L201), [TC-030867](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L202), [TC-030868](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L203), [TC-030869](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L204), [TC-030870](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L205), [TC-030873](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L206), [TC-030874](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L207), [TC-030875](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L208), [TC-030876](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L209), [TC-030877](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L210), [TC-030878](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L211), [TC-030879](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L212), [TC-030882](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L213), [TC-030883](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L214), [TC-030886](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L215), [TC-030887](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L216), [TC-030890](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L217), [TC-030891](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L218), [TC-030894](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L219), [TC-030895](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L220), [TC-030898](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L221), [TC-030899](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L222), [TC-030900](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L223), [TC-030901](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L224), [TC-030902](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L225), [TC-030903](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L226), [TC-030904](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L227), [TC-030905](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L228), [TC-030906](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L229), [TC-030907](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L230), [TC-030908](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L231), [TC-030909](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L232), [TC-030910](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L233), [TC-030911](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L234), [TC-030912](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L235), [TC-030913](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L236), [TC-030914](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L237), [TC-030916](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L238), [TC-030918](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L239), [TC-030920](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L240), [TC-030922](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L241), [TC-030923](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L242), [TC-030924](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L243), [TC-030925](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L244), [TC-030926](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L245), [TC-030927](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L246), [TC-030928](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L247), [TC-030929](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L248), [TC-030932](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L249), [TC-030933](#tc-030933) and 3 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-030628](#tc-030628) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L3)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-030628.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step1.purchase.json), [TD-TC-030628.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step2.reversal.json) |
| [TC-030933](#tc-030933) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L250)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Product Code sent empty → declined | Required field Product Code sent empty | [TD-TC-030933.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030933.json) |
| [TC-030729](#tc-030729) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L91)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-030729.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step1.auth-only.json), [TD-TC-030729.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step2.completion.json), [TD-TC-030729.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step3.totals.json) |
| [TC-030768](#tc-030768) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L123)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-030768.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step1.auth-only.json), [TD-TC-030768.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step2.completion.json), [TD-TC-030768.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step3.totals.json) |
| [TC-030738](#tc-030738) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L98)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America Direct Debit card (transaction not supported) -> declined | [TD-TC-030738.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030738.json) |
| [TC-030626](#tc-030626) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-030626.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030626.step1.purchase.json), [TD-TC-030626.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030626.step2.reversal.json) |
| [TC-030642](#tc-030642) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L17)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-030642.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030642.step1.purchase.json), [TD-TC-030642.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030642.step2.totals.json) |
| [TC-030629](#tc-030629) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L4)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-030629.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030629.step1.purchase.json), [TD-TC-030629.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030629.step2.reversal.json) |
| [TC-030852](#tc-030852) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L191)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-030852.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030852.step1.return.json), [TD-TC-030852.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030852.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-030628 | 1 | [TD-TC-030628.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5532818670830885` | Declared stand-in (awaiting_client_value): Account Number |
| TC-030628 | 1 | [TD-TC-030628.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `31071010053247347310` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-030628 | 1 | [TD-TC-030628.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `EB9E7F1194F0458AFE605946EA0F34691020` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-030628 | 2 | [TD-TC-030628.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5532818670830885` | Declared stand-in (awaiting_client_value): Account Number |
| TC-030628 | 2 | [TD-TC-030628.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3107` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-030933 | 1 | [TD-TC-030933.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030933.json#L14) → `Standard Message Data Segment → AccountNumber` | `5532771308655184` | Declared stand-in (awaiting_client_value): Account Number |
| TC-030933 | 1 | [TD-TC-030933.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030933.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `27121012907590266410` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-030933 | 1 | [TD-TC-030933.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030933.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `33DD8286B4D95F9E0CA8799C4D4D9329D2A2` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-030729 | 1 | [TD-TC-030729.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533425727048500` | Declared stand-in (awaiting_client_value): Account Number |
| TC-030729 | 1 | [TD-TC-030729.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `32031016152158715410` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-030729 | 1 | [TD-TC-030729.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `ADC7B45A912E8E7128CA745C9184BFCDA192` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-030729 | 2 | [TD-TC-030729.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533425727048500` | Declared stand-in (awaiting_client_value): Account Number |
| TC-030729 | 2 | [TD-TC-030729.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3203` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-030768 | 1 | [TD-TC-030768.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560984013784679` | Declared stand-in (awaiting_client_value): Account Number |
| TC-030768 | 1 | [TD-TC-030768.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `32082014582694001610` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-030768 | 1 | [TD-TC-030768.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `6297BA51CCD476457060658B59F74799FA0F` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-030768 | 2 | [TD-TC-030768.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560984013784679` | Declared stand-in (awaiting_client_value): Account Number |
| TC-030768 | 2 | [TD-TC-030768.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3208` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-030738 | 1 | [TD-TC-030738.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030738.json#L14) → `Standard Message Data Segment → AccountNumber` | `5567143694445430` | Declared stand-in (awaiting_client_value): Account Number |
| TC-030738 | 1 | [TD-TC-030738.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030738.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `2712` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-030626 | 1 | [TD-TC-030626.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030626.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5532726485841155` | Declared stand-in (awaiting_client_value): Account Number |
| TC-030626 | 1 | [TD-TC-030626.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030626.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `29031016571557554410` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-030626 | 1 | [TD-TC-030626.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030626.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `59036B637ACE30B06B199D0159A03D942ECE` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-030626 | 2 | [TD-TC-030626.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030626.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5532726485841155` | Declared stand-in (awaiting_client_value): Account Number |
| + 4 more with the same kind of finding: [TC-030626](#tc-030626), [TC-030642](#tc-030642), [TC-030629](#tc-030629), [TC-030852](#tc-030852) | | | | |

### Expected behavior

- Client to supply the value; recalculate the segment length when it is filled in.

### Why it matters

- Declared stand-in: test_data_meta/TD-TC-030628.step1.purchase.meta.json lists AccountNumber = '5532818670830885' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5532818670830885'.
- Declared stand-in: test_data_meta/TD-TC-030628.step1.purchase.meta.json lists CardDiscretionaryBlockData = '31071010053247347310' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '31071010053247347310'.
- Declared stand-in: test_data_meta/TD-TC-030628.step1.purchase.meta.json lists EncryptedPINBlockData = 'EB9E7F1194F0458AFE605946EA0F34691020' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'EB9E7F1194F0458AFE605946EA0F34691020'.
- Declared stand-in: test_data_meta/TD-TC-030628.step2.reversal.meta.json lists AccountNumber = '5532818670830885' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5532818670830885'.
- Declared stand-in: test_data_meta/TD-TC-030628.step2.reversal.meta.json lists CardDiscretionaryBlockData = '3107' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '3107'.
- Declared stand-in: test_data_meta/TD-TC-030933.meta.json lists AccountNumber = '5532771308655184' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5532771308655184'.
- Declared stand-in: test_data_meta/TD-TC-030933.meta.json lists CardDiscretionaryBlockData = '27121012907590266410' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '27121012907590266410'.
- Declared stand-in: test_data_meta/TD-TC-030933.meta.json lists EncryptedPINBlockData = '33DD8286B4D95F9E0CA8799C4D4D9329D2A2' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '33DD8286B4D95F9E0CA8799C4D4D9329D2A2'.
- Declared stand-in: test_data_meta/TD-TC-030729.step1.auth-only.meta.json lists AccountNumber = '5533425727048500' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5533425727048500'.
- Declared stand-in: test_data_meta/TD-TC-030729.step1.auth-only.meta.json lists CardDiscretionaryBlockData = '32031016152158715410' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '32031016152158715410'.
- Declared stand-in: test_data_meta/TD-TC-030729.step1.auth-only.meta.json lists EncryptedPINBlockData = 'ADC7B45A912E8E7128CA745C9184BFCDA192' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'ADC7B45A912E8E7128CA745C9184BFCDA192'.
- Declared stand-in: test_data_meta/TD-TC-030729.step2.completion.meta.json lists AccountNumber = '5533425727048500' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5533425727048500'.
- Declared stand-in: test_data_meta/TD-TC-030729.step2.completion.meta.json lists CardDiscretionaryBlockData = '3203' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '3203'.
- Declared stand-in: test_data_meta/TD-TC-030768.step1.auth-only.meta.json lists EncryptedPINBlockData = '6297BA51CCD476457060658B59F74799FA0F' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '6297BA51CCD476457060658B59F74799FA0F'.
- Declared stand-in: test_data_meta/TD-TC-030738.meta.json lists CardDiscretionaryBlockData = '2712' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '2712'.
- Declared stand-in: test_data_meta/TD-TC-030626.step1.purchase.meta.json lists EncryptedPINBlockData = '59036B637ACE30B06B199D0159A03D942ECE' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '59036B637ACE30B06B199D0159A03D942ECE'.
- Declared stand-in: test_data_meta/TD-TC-030642.step1.purchase.meta.json lists EncryptedPINBlockData = 'BECE5D4BF03D3536720EAA102ED503424307' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'BECE5D4BF03D3536720EAA102ED503424307'.
- Declared stand-in: test_data_meta/TD-TC-030629.step1.purchase.meta.json lists EncryptedPINBlockData = '031F27BD0561E3D859F81C9D38361985006D' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '031F27BD0561E3D859F81C9D38361985006D'.
- Declared stand-in: test_data_meta/TD-TC-030852.step1.return.meta.json lists AccountNumber = '5560848721861303' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560848721861303'.
- Declared stand-in: test_data_meta/TD-TC-030852.step1.return.meta.json lists CardDiscretionaryBlockData = '27121017015108133210' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '27121017015108133210'.
- Declared stand-in: test_data_meta/TD-TC-030852.step1.return.meta.json lists EncryptedPINBlockData = '660EA26222C1F3A2E636F2553DE87AA7C7A5' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '660EA26222C1F3A2E636F2553DE87AA7C7A5'.

### Acceptance criteria

- Client to supply the value; recalculate the segment length when it is filled in.

**Test data excerpt - [TC-030628](#tc-030628), step 1, `TD-TC-030628.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 14
"AccountNumber": "5532818670830885",
// expected
"AccountNumber": "5532818670830885",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
// actual - line 15
"CardDiscretionaryBlockData": "31071010053247347310",
// expected
"CardDiscretionaryBlockData": "31071010053247347310",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
// actual - line 16
"EncryptedPINBlockData": "EB9E7F1194F0458AFE605946EA0F34691020",
// expected
"EncryptedPINBlockData": "EB9E7F1194F0458AFE605946EA0F34691020",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d8"></a>

## Defect 8: Totals Request device versions are generated placeholders

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 4 shown (32 in the run) · **Defect id:** I-05 (also in 27-11 (74 test cases))

<details><summary>All 32 test cases of the run with this defect (click to expand)</summary>

[TC-030641](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L16), [TC-030642](#tc-030642), [TC-030659](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L32), [TC-030660](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L33), [TC-030677](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L48), [TC-030678](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L49), [TC-030695](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L64), [TC-030696](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L65), [TC-030728](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L90), [TC-030729](#tc-030729), [TC-030730](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L92), [TC-030767](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L122), [TC-030768](#tc-030768), [TC-030769](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L124), [TC-030802](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L150), [TC-030803](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L151), [TC-030804](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L152), [TC-030837](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L178), [TC-030838](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L179), [TC-030839](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L180), [TC-030851](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L190), [TC-030852](#tc-030852), [TC-030860](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L197), [TC-030861](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L198), [TC-030869](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L204), [TC-030870](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L205), [TC-030878](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L211), [TC-030879](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L212), [TC-030883](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L214), [TC-030887](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L216), [TC-030891](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L218), [TC-030895](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L220)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-030729](#tc-030729) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L91)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-030729.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step1.auth-only.json), [TD-TC-030729.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step2.completion.json), [TD-TC-030729.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step3.totals.json) |
| [TC-030768](#tc-030768) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L123)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-030768.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step1.auth-only.json), [TD-TC-030768.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step2.completion.json), [TD-TC-030768.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step3.totals.json) |
| [TC-030642](#tc-030642) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L17)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-030642.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030642.step1.purchase.json), [TD-TC-030642.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030642.step2.totals.json) |
| [TC-030852](#tc-030852) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L191)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-030852.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030852.step1.return.json), [TD-TC-030852.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030852.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-030729 | 3 | [TD-TC-030729.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step3.totals.json#L5) → `Totals Data Segment` | `7ZL1YRI2, 0A3ESXUJ, VDIATTCB` | The device version fields of the Totals Request are generated values |
| TC-030768 | 3 | [TD-TC-030768.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step3.totals.json#L5) → `Totals Data Segment` | `NMG11ZWP, VGBMK4MR, A4AFKBOH` | The device version fields of the Totals Request are generated values |
| TC-030642 | 2 | [TD-TC-030642.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030642.step2.totals.json#L5) → `Totals Data Segment` | `MH5XBXTJ, QMD2A2DT, DMM07NMM` | The device version fields of the Totals Request are generated values |
| TC-030852 | 2 | [TD-TC-030852.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030852.step2.totals.json#L5) → `Totals Data Segment` | `2RLC66CR, EDWGNTC4, H682FLOX` | The device version fields of the Totals Request are generated values |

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

**Test data excerpt - [TC-030729](#tc-030729), step 3, `TD-TC-030729.step3.totals.json` (selected fields, actual then expected):**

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

[TC-030729](#tc-030729), [TC-030768](#tc-030768), [TC-030803](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L151), [TC-030838](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L179)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-030729](#tc-030729) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L91)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-030729.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step1.auth-only.json), [TD-TC-030729.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step2.completion.json), [TD-TC-030729.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step3.totals.json) |
| [TC-030768](#tc-030768) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L123)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-030768.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step1.auth-only.json), [TD-TC-030768.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step2.completion.json), [TD-TC-030768.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-030729 | 3 | [TD-TC-030729.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step3.totals.json#L5) → `Totals Data Segment` | `DB  ` | The Authorization Only step has no AO bucket in the totals |
| TC-030768 | 3 | [TD-TC-030768.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step3.totals.json#L5) → `Totals Data Segment` | `DB  ` | The Authorization Only step has no AO bucket in the totals |

### Expected behavior

- Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.

### Why it matters

- Section 12.6 lists Preauthorization (AO) as bucket 4, and the grand total leaves the AO bucket out. This flow has an approved Authorization Only, but only the DB bucket is sent. ATL105 says cancellations subtract from the AO bucket; it does not say whether a completed authorization stays in it.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" ([ATL105 text line 3719](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3719))

**Test data excerpt - [TC-030729](#tc-030729), step 3, `TD-TC-030729.step3.totals.json` (selected fields, actual then expected):**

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

[TC-030626](#tc-030626), [TC-030634](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L9), [TC-030635](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L10), [TC-030636](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L11), [TC-030638](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L13), [TC-030639](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L14), [TC-030640](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L15), [TC-030641](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L16), [TC-030652](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L25), [TC-030653](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L26), [TC-030654](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L27), [TC-030656](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L29), [TC-030657](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L30), [TC-030658](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L31), [TC-030659](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L32), [TC-030670](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L41), [TC-030671](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L42), [TC-030672](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L43), [TC-030674](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L45), [TC-030675](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L46), [TC-030676](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L47), [TC-030677](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L48), [TC-030688](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L57), [TC-030689](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L58), [TC-030690](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L59), [TC-030692](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L61), [TC-030693](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L62), [TC-030694](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L63), [TC-030695](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L64), [TC-030699](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L66), [TC-030721](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L83), [TC-030723](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L85), [TC-030724](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L86), [TC-030727](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L89), [TC-030728](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L90), [TC-030739](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L99), [TC-030760](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L115), [TC-030762](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L117), [TC-030763](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L118), [TC-030766](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L121), [TC-030767](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L122), [TC-030795](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L143), [TC-030797](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L145), [TC-030798](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L146), [TC-030801](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L149), [TC-030802](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L150), [TC-030830](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L171), [TC-030832](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L173), [TC-030833](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L174), [TC-030836](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L177), [TC-030837](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L178), [TC-030845](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L184), [TC-030846](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L185), [TC-030847](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L186), [TC-030848](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L187), [TC-030849](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L188), [TC-030850](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L189), [TC-030851](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L190), [TC-030852](#tc-030852), [TC-030855](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L192), [TC-030856](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L193), [TC-030857](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L194), [TC-030858](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L195), [TC-030859](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L196), [TC-030860](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L197), [TC-030861](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L198), [TC-030864](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L199), [TC-030865](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L200), [TC-030866](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L201), [TC-030867](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L202), [TC-030868](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L203), [TC-030869](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L204), [TC-030870](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L205), [TC-030873](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L206), [TC-030874](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L207), [TC-030875](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L208), [TC-030876](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L209), [TC-030877](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L210), [TC-030878](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L211), [TC-030879](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L212), [TC-030882](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L213), [TC-030883](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L214), [TC-030886](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L215), [TC-030887](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L216), [TC-030890](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L217), [TC-030891](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L218), [TC-030894](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L219), [TC-030895](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L220), [TC-030907](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L230), [TC-030909](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L232), [TC-030911](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L234), [TC-030913](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L236), [TC-030922](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L241), [TC-030923](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L242), [TC-030924](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L243), [TC-030925](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L244)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-030626](#tc-030626) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L1)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-030626.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030626.step1.purchase.json), [TD-TC-030626.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030626.step2.reversal.json) |
| [TC-030852](#tc-030852) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L191)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-030852.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030852.step1.return.json), [TD-TC-030852.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030852.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-030626 | - | test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)` | `expected_response.response_code (step 2)` = `null` | The test case accepts several Response Codes instead of one |
| TC-030852 | - | test case record [test_cases.jsonl line 191](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L191) → `step 1 expected_response` | `step 1 expected_response` = `null` | The test case does not state the expected Response Code |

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

[TC-030852](#tc-030852), [TC-030861](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L198), [TC-030870](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L205), [TC-030879](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L212)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-030852](#tc-030852) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L191)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-030852.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030852.step1.return.json), [TD-TC-030852.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030852.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-030852 | 2 | [TD-TC-030852.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030852.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

### Why it matters

- Section 9.2: a Merchandise Return increases the count and decreases the dollar amount, so the card bucket nets to count 00001 and amount -$15.00. Card Type Total Amount (Element 15) is a fixed-length unsigned 8-digit amount and ATL105 does not say how a negative net amount is sent; the file sends 00000000.

### Acceptance criteria

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places" ([ATL105 text line 21868](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21868))

**Test data excerpt - [TC-030852](#tc-030852), step 2, `TD-TC-030852.step2.totals.json` (selected fields, actual then expected):**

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

[TC-030701](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L68), [TC-030709](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L74), [TC-030719](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L82), [TC-030740](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L100), [TC-030748](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L106), [TC-030758](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L114), [TC-030775](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L128), [TC-030783](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L134), [TC-030793](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L142), [TC-030810](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L156), [TC-030818](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L162), [TC-030828](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L170), [TC-030932](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L249), [TC-030933](#tc-030933), [TC-030934](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L251), [TC-030936](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L252), [TC-030938](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L253)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-030933](#tc-030933) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L250)) | `pending_sme` | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Product Code sent empty → declined | Required field Product Code sent empty | [TD-TC-030933.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030933.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-030933 | - | test case record [test_cases.jsonl line 250](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L250) → `spec_basis[1]` | `spec_basis[1]` = `p.400: "Product Code: N max 3"` | The quote cited for p.400 is not word-for-word in ATL105 |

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
| Information | Join Account Number and expiry with '=' in the wire message | [TC-030628](#tc-030628), [TC-030729](#tc-030729), [TC-030768](#tc-030768), [TC-030738](#tc-030738), [TC-030626](#tc-030626), [TC-030629](#tc-030629) | `5532818670830885 / 3107` | [TD-TC-030628.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step2.reversal.json#L14), [TD-TC-030628.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5532818670830885=3107. No change in the test data. |
| Intended violation of a negative test (correct) | Step 2: same sequence number as the original - check failed | [TC-030628](#tc-030628) | `000002` | [TD-TC-030628.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `306281`). |
| Intended violation of a negative test (correct) | Approval Number is empty | [TC-030738](#tc-030738) | `(empty)` | [TD-TC-030738.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030738.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Approval Number.`). |
| Intended violation of a negative test (correct) | Step 2: same terminal as the original - check failed | [TC-030629](#tc-030629) | `JX41894821002` | [TD-TC-030629.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030629.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `JX41894821001`). |

<a id="test-data"></a>

## Test data - actual and expected, per test case

For each test case: its findings (actual value, where it is, what it should be), the test data as delivered (click to expand) and the expected test data - the same file with every change; each changed line ends with a `//` comment naming the defect id. Values in `<...>` must come from the client, BUYPASS or the previous response.

<a id="tc-030628"></a>

### TC-030628 (BR46_TS1_TC3) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8011` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 3](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L3) · **Every field against ATL105:** [Result_MD_Folder/TC-030628.md](Result_MD_Folder/TC-030628.md) · **Step-by-step guide:** [TC-030628-Manual-Validation.md](Manual%20Validation/TC-030628-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-030628.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8011` | [TD-TC-030628.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '011' = see Appendix E. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-030628.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step1.purchase.json#L9), [TD-TC-030628.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532818670830885` | [TD-TC-030628.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `31071010053247347310` | [TD-TC-030628.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `EB9E7F1194F0458AFE605946EA0F34691020` | [TD-TC-030628.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532818670830885` | [TD-TC-030628.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3107` | [TD-TC-030628.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-030628.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `306281`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5532818670830885 / 3107` | [TD-TC-030628.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step2.reversal.json#L14), [TD-TC-030628.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5532818670830885=3107. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-030628.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5532818670830885",
      "CardDiscretionaryBlockData": "31071010053247347310",
      "EncryptedPINBlockData": "EB9E7F1194F0458AFE605946EA0F34691020",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "306281",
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

<details open><summary>Test data - expected, step 1: TD-TC-030628.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5532818670830885",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "31071010053247347310",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "EB9E7F1194F0458AFE605946EA0F34691020",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "306281",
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

<details><summary>Test data - actual, step 2: TD-TC-030628.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5532818670830885",
      "CardDiscretionaryBlockData": "3107",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "SAKHH1",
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

<details open><summary>Test data - expected, step 2: TD-TC-030628.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5532818670830885",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3107",  // INFO: the wire message sends AccountNumber '=' this value: 5532818670830885=3107; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('306281') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "SAKHH1",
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

<a id="tc-030933"></a>

### TC-030933 (BR46_TS13_TC1) - Required field Product Code sent empty

**Test name:** BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Product Code sent empty → declined. **What the test does:** step 1 sends `E011` (Balance Inquiry), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 250](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L250) · **Every field against ATL105:** [Result_MD_Folder/TC-030933.md](Result_MD_Folder/TC-030933.md) · **Step-by-step guide:** [TC-030933-Manual-Validation.md](Manual%20Validation/TC-030933-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `E011` | [TD-TC-030933.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030933.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'E' = Balance Inquiry; Card Type '011' = see Appendix E. |
| D-09 | Table 005 value is not valid | Test data defect | `021` | [TD-TC-030933.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030933.json#L27) → `Variable Information Data Segment → VariableInformationSection[0]` | 021 |
| Q-03 | The quote cited for p.400 is not word-for-word in ATL105 | Citation issue | `spec_basis[1]` = `p.400: "Product Code: N max 3"` | test case record [test_cases.jsonl line 250](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L250) → `spec_basis[1]` | Quote the text exactly as it appears on the page. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-030933.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030933.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532771308655184` | [TD-TC-030933.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030933.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `27121012907590266410` | [TD-TC-030933.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030933.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `33DD8286B4D95F9E0CA8799C4D4D9329D2A2` | [TD-TC-030933.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030933.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-030933.json (click to expand)</summary>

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
      "AccountNumber": "5532771308655184",
      "CardDiscretionaryBlockData": "27121012907590266410",
      "EncryptedPINBlockData": "33DD8286B4D95F9E0CA8799C4D4D9329D2A2",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "309331",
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

<details open><summary>Test data - expected, step 1: TD-TC-030933.json (changed lines end with //)</summary>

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
      "AccountNumber": "5532771308655184",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "27121012907590266410",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "33DD8286B4D95F9E0CA8799C4D4D9329D2A2",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "309331",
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

<a id="tc-030729"></a>

### TC-030729 (BR46_TS5_TC26) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3011` (POS Authorization Only), expected Response Code `2`; step 2 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 91](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L91) · **Every field against ATL105:** [Result_MD_Folder/TC-030729.md](Result_MD_Folder/TC-030729.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `3011` | [TD-TC-030729.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '011' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-030729.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `DB  ` | [TD-TC-030729.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-030729.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `7ZL1YRI2, 0A3ESXUJ, VDIATTCB` | [TD-TC-030729.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-030729.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step1.auth-only.json#L9), [TD-TC-030729.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533425727048500` | [TD-TC-030729.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `32031016152158715410` | [TD-TC-030729.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `ADC7B45A912E8E7128CA745C9184BFCDA192` | [TD-TC-030729.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533425727048500` | [TD-TC-030729.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3203` | [TD-TC-030729.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `DB  ` | [TD-TC-030729.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5533425727048500 / 3203` | [TD-TC-030729.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step2.completion.json#L14), [TD-TC-030729.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5533425727048500=3203. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-030729.step1.auth-only.json (click to expand)</summary>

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
      "AccountNumber": "5533425727048500",
      "CardDiscretionaryBlockData": "32031016152158715410",
      "EncryptedPINBlockData": "ADC7B45A912E8E7128CA745C9184BFCDA192",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "307291",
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

<details open><summary>Test data - expected, step 1: TD-TC-030729.step1.auth-only.json (changed lines end with //)</summary>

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
      "AccountNumber": "5533425727048500",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "32031016152158715410",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "ADC7B45A912E8E7128CA745C9184BFCDA192",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "307291",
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

<details><summary>Test data - actual, step 2: TD-TC-030729.step2.completion.json (click to expand)</summary>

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
      "AccountNumber": "5533425727048500",
      "CardDiscretionaryBlockData": "3203",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "307291",
      "ApprovalNumber": "ZHCCU6",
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

<details open><summary>Test data - expected, step 2: TD-TC-030729.step2.completion.json (changed lines end with //)</summary>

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
      "AccountNumber": "5533425727048500",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3203",  // INFO: the wire message sends AccountNumber '=' this value: 5533425727048500=3203; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "307291",
      "ApprovalNumber": "ZHCCU6",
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

<details><summary>Test data - actual, step 3: TD-TC-030729.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "7ZL1YRI2",
      "SoftwareVersion": "0A3ESXUJ",
      "FirmwareVersion": "VDIATTCB",
      "SequenceNumber": "307292",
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

<details open><summary>Test data - expected, step 3: TD-TC-030729.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "7ZL1YRI2",
      "SoftwareVersion": "0A3ESXUJ",
      "FirmwareVersion": "VDIATTCB",
      "SequenceNumber": "307292",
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

<a id="tc-030768"></a>

### TC-030768 (BR46_TS6_TC24) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3011` (POS Authorization Only), expected Response Code `2`; step 2 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 123](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L123) · **Every field against ATL105:** [Result_MD_Folder/TC-030768.md](Result_MD_Folder/TC-030768.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `3011` | [TD-TC-030768.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '011' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-030768.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `DB  ` | [TD-TC-030768.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-030768.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `NMG11ZWP, VGBMK4MR, A4AFKBOH` | [TD-TC-030768.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-030768.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step1.auth-only.json#L9), [TD-TC-030768.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560984013784679` | [TD-TC-030768.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `32082014582694001610` | [TD-TC-030768.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `6297BA51CCD476457060658B59F74799FA0F` | [TD-TC-030768.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560984013784679` | [TD-TC-030768.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3208` | [TD-TC-030768.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `DB  ` | [TD-TC-030768.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560984013784679 / 3208` | [TD-TC-030768.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step2.completion.json#L14), [TD-TC-030768.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560984013784679=3208. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-030768.step1.auth-only.json (click to expand)</summary>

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
      "AccountNumber": "5560984013784679",
      "CardDiscretionaryBlockData": "32082014582694001610",
      "EncryptedPINBlockData": "6297BA51CCD476457060658B59F74799FA0F",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "307681",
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

<details open><summary>Test data - expected, step 1: TD-TC-030768.step1.auth-only.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560984013784679",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "32082014582694001610",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "6297BA51CCD476457060658B59F74799FA0F",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "307681",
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

<details><summary>Test data - actual, step 2: TD-TC-030768.step2.completion.json (click to expand)</summary>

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
      "AccountNumber": "5560984013784679",
      "CardDiscretionaryBlockData": "3208",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "307681",
      "ApprovalNumber": "76EZ59",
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

<details open><summary>Test data - expected, step 2: TD-TC-030768.step2.completion.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560984013784679",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3208",  // INFO: the wire message sends AccountNumber '=' this value: 5560984013784679=3208; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "307681",
      "ApprovalNumber": "76EZ59",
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

<details><summary>Test data - actual, step 3: TD-TC-030768.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "NMG11ZWP",
      "SoftwareVersion": "VGBMK4MR",
      "FirmwareVersion": "A4AFKBOH",
      "SequenceNumber": "307682",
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

<details open><summary>Test data - expected, step 3: TD-TC-030768.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "NMG11ZWP",
      "SoftwareVersion": "VGBMK4MR",
      "FirmwareVersion": "A4AFKBOH",
      "SequenceNumber": "307682",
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

<a id="tc-030738"></a>

### TC-030738 (BR46_TS5_TC33) - Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America Direct Debit card (transaction not supported) -> declined

**Test name:** BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm). **What the test does:** step 1 sends `C011` (Mail/Phone Reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 98](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L98) · **Every field against ATL105:** [Result_MD_Folder/TC-030738.md](Result_MD_Folder/TC-030738.md) · **Step-by-step guide:** [TC-030738-Manual-Validation.md](Manual%20Validation/TC-030738-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `C011` | [TD-TC-030738.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030738.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '011' = see Appendix E. |
| C-02 | The rule this negative test claims to break is not in ATL105 | Test case defect | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America Direct Debit card (transaction not supported) -> declined`; expected Response Code `1` | test case record [test_cases.jsonl line 98](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L98) → `test_objective` | Remove or rewrite the test around a rule ATL105 states. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-030738.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030738.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567143694445430` | [TD-TC-030738.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030738.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2712` | [TD-TC-030738.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030738.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Approval Number is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-030738.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030738.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Approval Number.`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5567143694445430 / 2712` | [TD-TC-030738.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030738.json#L14), [TD-TC-030738.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030738.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5567143694445430=2712. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-030738.json (click to expand)</summary>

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
      "AccountNumber": "5567143694445430",
      "CardDiscretionaryBlockData": "2712",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "307381",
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

<details open><summary>Test data - expected, step 1: TD-TC-030738.json (changed lines end with //)</summary>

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
      "AccountNumber": "5567143694445430",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2712",  // INFO: the wire message sends AccountNumber '=' this value: 5567143694445430=2712; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "307381",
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

<a id="tc-030626"></a>

### TC-030626 (BR46_TS1_TC1) - Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier

**Test name:** BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved. **What the test does:** step 1 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8011` (Purchase reversal), expected Response Code 0/2.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L1) · **Every field against ATL105:** [Result_MD_Folder/TC-030626.md](Result_MD_Folder/TC-030626.md) · **Step-by-step guide:** [TC-030626-Manual-Validation.md](Manual%20Validation/TC-030626-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-030626.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030626.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `8011` | [TD-TC-030626.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030626.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '011' = see Appendix E. |
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 2)` = `null` | test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-030626.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030626.step1.purchase.json#L9), [TD-TC-030626.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030626.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532726485841155` | [TD-TC-030626.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030626.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `29031016571557554410` | [TD-TC-030626.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030626.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `59036B637ACE30B06B199D0159A03D942ECE` | [TD-TC-030626.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030626.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532726485841155` | [TD-TC-030626.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030626.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2903` | [TD-TC-030626.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030626.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5532726485841155 / 2903` | [TD-TC-030626.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030626.step2.reversal.json#L14), [TD-TC-030626.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030626.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5532726485841155=2903. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-030626.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5532726485841155",
      "CardDiscretionaryBlockData": "29031016571557554410",
      "EncryptedPINBlockData": "59036B637ACE30B06B199D0159A03D942ECE",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "306261",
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

<details open><summary>Test data - expected, step 1: TD-TC-030626.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5532726485841155",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "29031016571557554410",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "59036B637ACE30B06B199D0159A03D942ECE",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "306261",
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

<details><summary>Test data - actual, step 2: TD-TC-030626.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5532726485841155",
      "CardDiscretionaryBlockData": "2903",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "306261",
      "ApprovalNumber": "ELQOB7",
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

<details open><summary>Test data - expected, step 2: TD-TC-030626.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5532726485841155",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2903",  // INFO: the wire message sends AccountNumber '=' this value: 5532726485841155=2903; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "306261",
      "ApprovalNumber": "ELQOB7",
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

<a id="tc-030642"></a>

### TC-030642 (BR46_TS1_TC17) - Running total / state: Purchase/Capture approved -> Totals Request

**Test name:** BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 17](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L17) · **Every field against ATL105:** [Result_MD_Folder/TC-030642.md](Result_MD_Folder/TC-030642.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-030642.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030642.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `DB  ` | [TD-TC-030642.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030642.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `MH5XBXTJ, QMD2A2DT, DMM07NMM` | [TD-TC-030642.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030642.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-030642.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030642.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5568178306290930` | [TD-TC-030642.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030642.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `29091013440158997010` | [TD-TC-030642.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030642.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `BECE5D4BF03D3536720EAA102ED503424307` | [TD-TC-030642.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030642.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-030642.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5568178306290930",
      "CardDiscretionaryBlockData": "29091013440158997010",
      "EncryptedPINBlockData": "BECE5D4BF03D3536720EAA102ED503424307",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "306421",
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

<details open><summary>Test data - expected, step 1: TD-TC-030642.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5568178306290930",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "29091013440158997010",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "BECE5D4BF03D3536720EAA102ED503424307",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "306421",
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

<details><summary>Test data - actual, step 2: TD-TC-030642.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "MH5XBXTJ",
      "SoftwareVersion": "QMD2A2DT",
      "FirmwareVersion": "DMM07NMM",
      "SequenceNumber": "306422",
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

<details open><summary>Test data - expected, step 2: TD-TC-030642.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "MH5XBXTJ",
      "SoftwareVersion": "QMD2A2DT",
      "FirmwareVersion": "DMM07NMM",
      "SequenceNumber": "306422",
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

<a id="tc-030629"></a>

### TC-030629 (BR46_TS1_TC4) - Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined

**Test name:** BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm). **What the test does:** step 1 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8011` (Purchase reversal), expected Response Code `1`.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 4](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L4) · **Every field against ATL105:** [Result_MD_Folder/TC-030629.md](Result_MD_Folder/TC-030629.md) · **Step-by-step guide:** [TC-030629-Manual-Validation.md](Manual%20Validation/TC-030629-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-030629.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030629.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8011` | [TD-TC-030629.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030629.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '011' = see Appendix E. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-030629.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030629.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5564114576071779` | [TD-TC-030629.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030629.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `31011016758497705610` | [TD-TC-030629.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030629.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `031F27BD0561E3D859F81C9D38361985006D` | [TD-TC-030629.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030629.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5564114576071779` | [TD-TC-030629.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030629.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3101` | [TD-TC-030629.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030629.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| C-07 | The 'different terminal' is a generated value not set up at BUYPASS | To confirm with BUYPASS / SME | `JX41894821002` | [TD-TC-030629.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030629.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Use a second real terminal of the same merchant. |
| N-01 | Step 2: same terminal as the original - check failed | Intended violation of a negative test (correct) | `JX41894821002` | [TD-TC-030629.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030629.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `JX41894821001`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5564114576071779 / 3101` | [TD-TC-030629.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030629.step2.reversal.json#L14), [TD-TC-030629.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030629.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5564114576071779=3101. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-030629.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5564114576071779",
      "CardDiscretionaryBlockData": "31011016758497705610",
      "EncryptedPINBlockData": "031F27BD0561E3D859F81C9D38361985006D",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "306291",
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

<details open><summary>Test data - expected, step 1: TD-TC-030629.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5564114576071779",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "31011016758497705610",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "031F27BD0561E3D859F81C9D38361985006D",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "306291",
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

<details><summary>Test data - actual, step 2: TD-TC-030629.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5564114576071779",
      "CardDiscretionaryBlockData": "3101",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "306291",
      "ApprovalNumber": "TA1ID3",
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

<details open><summary>Test data - expected, step 2: TD-TC-030629.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5564114576071779",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3101",  // INFO: the wire message sends AccountNumber '=' this value: 5564114576071779=3101; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "306291",
      "ApprovalNumber": "TA1ID3",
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

<a id="tc-030852"></a>

### TC-030852 (BR46_TS9_TC8) - Running total / state: Merchandise Return approved -> Totals Request

**Test name:** BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `7011` (Merchandise return), expected Response Code 0/2; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `pending_sme` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 191](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L191) · **Every field against ATL105:** [Result_MD_Folder/TC-030852.md](Result_MD_Folder/TC-030852.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `7011` | [TD-TC-030852.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030852.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '7' = Merchandise return; Card Type '011' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `DB  ` | [TD-TC-030852.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030852.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 1 expected_response` = `null` | test case record [test_cases.jsonl line 191](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L191) → `step 1 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `2RLC66CR, EDWGNTC4, H682FLOX` | [TD-TC-030852.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030852.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-030852.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030852.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560848721861303` | [TD-TC-030852.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030852.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `27121017015108133210` | [TD-TC-030852.step1.return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030852.step1.return.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `660EA26222C1F3A2E636F2553DE87AA7C7A5` | [TD-TC-030852.step1.return.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030852.step1.return.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-06 | The totals do not match the transactions of the flow | To confirm with BUYPASS / SME | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-030852.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030852.step2.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS how a negative net amount is reported in the Totals Request. |

<details><summary>Test data - actual, step 1: TD-TC-030852.step1.return.json (click to expand)</summary>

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
      "AccountNumber": "5560848721861303",
      "CardDiscretionaryBlockData": "27121017015108133210",
      "EncryptedPINBlockData": "660EA26222C1F3A2E636F2553DE87AA7C7A5",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "308521",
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

<details open><summary>Test data - expected, step 1: TD-TC-030852.step1.return.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560848721861303",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "27121017015108133210",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "660EA26222C1F3A2E636F2553DE87AA7C7A5",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "308521",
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

<details><summary>Test data - actual, step 2: TD-TC-030852.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "2RLC66CR",
      "SoftwareVersion": "EDWGNTC4",
      "FirmwareVersion": "H682FLOX",
      "SequenceNumber": "308522",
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

<details open><summary>Test data - expected, step 2: TD-TC-030852.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "2RLC66CR",
      "SoftwareVersion": "EDWGNTC4",
      "FirmwareVersion": "H682FLOX",
      "SequenceNumber": "308522",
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

1. **Other negative tests that break a second rule besides the one under test** - open [TC-030628](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L3) and read the test name and objective, then open [TD-TC-030628.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode`: actual `0011`; expected: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.
2. **Totals Request does not match the transactions of the flow** - open [TC-030729](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L91) and read the test name and objective, then open [TD-TC-030729.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step3.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Count 00001, amount 00001500, grand total 00001500
3. **Negative tests whose premise is not in ATL105 - the expected decline is not justified** - open [TC-030738](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L98) and read the test name and objective, then open test case record [test_cases.jsonl line 98](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L98) → `test_objective`: actual `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America Direct Debit card (transaction not supported) -> declined`; expected Response Code `1`; expected: Remove or rewrite the test around a rule ATL105 states.
4. **The Terminal Identifier is a generated placeholder, yet the test cases are marked ready** - open [TC-030628](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L3) and read the test name and objective, then open [TD-TC-030628.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step1.purchase.json#L9), [TD-TC-030628.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821001`; expected: Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
5. **Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)** - open [TC-030729](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L91) and read the test name and objective, then open [TD-TC-030729.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode`: actual `3011`; expected: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '011' = see Appendix E.
6. **'Different terminal' negative tests use a terminal BUYPASS does not know** - open [TC-030629](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L4) and read the test name and objective, then open [TD-TC-030629.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030629.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821002`; expected: Use a second real terminal of the same merchant.
7. **Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)** - open [TC-030628](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L3) and read the test name and objective, then open [TD-TC-030628.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber`: actual `5532818670830885`; expected: Client to supply the value; recalculate the segment length when it is filled in.
8. **Totals Request device versions are generated placeholders** - open [TC-030729](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L91) and read the test name and objective, then open [TD-TC-030729.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step3.totals.json#L5) → `Totals Data Segment`: actual `7ZL1YRI2, 0A3ESXUJ, VDIATTCB`; expected: Use the versions of the certified device that runs the test.
9. **Totals: Authorization Only (AO) bucket after the flow** - open [TC-030729](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L91) and read the test name and objective, then open [TD-TC-030729.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step3.totals.json#L5) → `Totals Data Segment`: actual `DB  `; expected: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
10. **Expected Response Code not stated for a step, or several codes accepted** - open [TC-030626](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L1) and read the test name and objective, then open test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)`: actual `expected_response.response_code (step 2)` = `null`; expected: State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
11. **Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts** - open [TC-030852](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L191) and read the test name and objective, then open [TD-TC-030852.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030852.step2.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
12. **ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context** - open [TC-030933](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L250) and read the test name and objective, then open test case record [test_cases.jsonl line 250](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl#L250) → `spec_basis[1]`: actual `spec_basis[1]` = `p.400: "Product Code: N max 3"`; expected: Quote the text exactly as it appears on the page.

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
Run key `bank_of_america_direct_debit:main:20261130-173109-f20cf6` - 17 result(s) recorded by the AI / SME review between 2026-11-30T18:10 and 2026-11-30T18:23: COMPLIANT 5 · REJECTED 5 · NEEDS_SME 4 · CONFIRMED 3. Every rule id and quote was checked against the ATL105 v2026-5 compendium when it was recorded (`add-finding` refuses anything else); corrected results are replaced by their correction.

| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | Rationale | By |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `8203547c` | **COMPLIANT** | TC-030626 | NONE | Segment 111 -> Table 082 | `Table 082 (absent)` | Table 082 on Incremental Authorization transaction types | CODE-RULE-063 | high | Worklist main A1: Opened TD-TC-030626.step1.purchase.json, TD-TC-030626.step2.reversal.json and its sidecar. The test case is a Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier (BR46_TS1_TC1), not an Incremental Authorization s | copilot |
| 2 | `42934bd9` | **COMPLIANT** | TC-030626 | NONE | Segments 102/111 -> non-fuel product measurement | `No Segment 102 or Table 078` | Apply when non-fuel product data is carried | ELEM-B-RULE-140 | high | Worklist main A2: Opened TD-TC-030626.step1.purchase.json, TD-TC-030626.step2.reversal.json and its sidecar. The request has no product-code segment or Table 078; compliance is limited to the absence of this conditional payload - no fleet product payload was validated. | copilot |
| 3 | `ba1fa64f` | **COMPLIANT** | TC-030633 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 2777` | Table 082 with a 4-character Terminal Transaction Number | VARINFO-RULE-195 | high | Worklist main A3: Opened TD-TC-030633.json and its sidecar. The 'Decision table: Purchase/Capture with incremental = original' (BR46_TS1_TC8) request sends Table 082 with length 004 (2777, an awaited client value). The mandate is for Discover only; the Bank of America Direct Debit request carries th | copilot |
| 4 | `69b76ad5` | **NEEDS_SME** | TC-030633 | NONE | Segment 111 -> Table 082 | `2777; awaiting_client_value` | Unique TTN per open original IA; retained across its series | VARINFO-RULE-196 | medium | Worklist main A4: Opened TD-TC-030633.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. | copilot |
| 5 | `cf0f6c2d` | **COMPLIANT** | TC-030633 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 2777` | Table 082 may be sent; the optionality statement covers Visa / MasterCard / Amex | VARINFO-RULE-197 | high | Worklist main A5: Opened TD-TC-030633.json and its sidecar. The rule makes Table 082 optional for Visa, MasterCard and Amex; the Bank of America Direct Debit request sends it anyway, so its presence cannot break the rule. | copilot |
| 6 | `86e426bf` | **COMPLIANT** | TC-030739 | NONE | Segment 111 -> Table 032 | `08001I` | Do not send or interpret sub-table 11 as a refund authorization indicator | VARINFO-RULE-167 | high | Worklist main A6: Opened TD-TC-030739.json and its sidecar; Table 032 carries sub-table(s) 08, not the reserved sub-table 11. | copilot |
| 7 | `04899759` | **REJECTED** | TC-030628 | D-09 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0011 (card type 011)` | An Appendix E-2b financial card type of the debit card family (011 is listed as '011 Debit checking Debit'); not 020 Credit | - | high | Worklist main C1: Opened TD-TC-030628.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Bank of America Direct Debit test and Appendix E-2b lists 011 as a financial Prompt Code card type of the debit card family; the 'not 020' finding is a framework fa | copilot |
| 8 | `3b61085c` | **CONFIRMED** | TC-030729 | D-01 (TOTALS_FLOW_MISMATCH) | Step 3 Segment 105 -> totals | `DB count 00001, amount 00000000, grand total 00000000` | count 00001, amount 00001500, grand total 00001500 for this flow | CODE-RULE-052 | high | Worklist main C2: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, bu | copilot |
| 9 | `675cf096` | **REJECTED** | TC-030738 | C-02 (X_NEG_PREMISE) | Test objective (negative premise) | `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America Direct Debit card (transaction not supp` | Keep the negative test: Mail/Phone Reversal is not a supported debit card transaction | - | high | Worklist main C3: Opened TD-TC-030738.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of Bank of America Direct Debit: the debit card list of supported transactions does not include Mail/Phone Reversal, so the negative premise is grounded. | copilot |
| 10 | `10c933e3` | **REJECTED** | TC-030626 | D-11 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0011 (card type 011)` | An Appendix E-2b financial card type of the debit card family (011 is listed as '011 Debit checking Debit'); not 020 Credit | - | high | Worklist main C4: Opened TD-TC-030626.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Bank of America Direct Debit test and Appendix E-2b lists 011 as a financial Prompt Code card type of the debit card family; the 'not 020' finding is a framework fa | copilot |
| 11 | `a3307319` | **REJECTED** | TC-030629 | C-07 (X_NEG_RANDOM_TERMINAL) | Step 2 Segment 100 -> TerminalIdentifier | `JX41894821002 (step 1 JX41894821001)` | A second terminal assigned and set up by BUYPASS for execution | - | high | Worklist main C5: Opened TD-TC-030629.step1.purchase.json, TD-TC-030629.step2.reversal.json and their sidecars. The different-terminal step deliberately uses a second generated Terminal Identifier (JX41894821002); the recorded BA/dev decision for C-07 classes this generated terminal as an environmen | copilot |
| 12 | `e62c6ce2` | **NEEDS_SME** | TC-030626 | C-04 (EXPECTED_RESPONSE_OPEN) | Expected Response Code | `any of 0, 2` | An operation-specific Response Code oracle | - | medium | Worklist main C6: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-030626.step1.purchase. | copilot |
| 13 | `7bf6de37` | **NEEDS_SME** | TC-030729 | S-02 (TOTALS_AO_BUCKET) | Segment 105 -> AO bucket | `DB  ` | Clarify the AO bucket treatment after the flow | CODE-RULE-053 | medium | Worklist main C7: Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-030729.step1.aut | copilot |
| 14 | `9d6ff1f5` | **NEEDS_SME** | TC-030852 | S-06 (TOTALS_NEGATIVE_NET) | Segment 105 -> totals | `count 00001, amount 00000000, grand total 00000000` | BUYPASS-confirmed encoding of a negative amount after the return | CODE-RULE-052 | medium | Worklist main C8: Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-030852.step1.return.json, TD-TC-030852.step2.totals.json. | copilot |
| 15 | `70baa52a` | **CONFIRMED** | TC-030626 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5532726485841155` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E1: Opened TD-TC-030626.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not  | copilot |
| 16 | `a2c5c42d` | **CONFIRMED** | TC-030628 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5532818670830885` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E2: Opened TD-TC-030628.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not  | copilot |
| 17 | `6dd44bcc` | **REJECTED** | TC-030642 | D-11 (FIELD_105_13) | Step 2 Segment 105 -> CardLabel | `'DB'` | 'DB' (Section 9.2 category of this flow), as sent | - | high | Additional review of easy-read card P5 (FIELD_105_13, not in the worklist): opened TD-TC-030642.step1.purchase.json, TD-TC-030642.step2.totals.json. The totals request (line 20) uses the 'DB' category and debit card transactions, which Section 9.2 groups under 'DB'. The validator expects the CC buck | copilot |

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
| [test_cases/test_cases.jsonl](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_cases/test_cases.jsonl) | `7dbb44a9fc55d7ce…` | yes |
| [test_data/TD-TC-030628.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step1.purchase.json) | `1dd9250aca871617…` | yes |
| [test_data/TD-TC-030628.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030628.step2.reversal.json) | `ad8b0c3a449b9b32…` | yes |
| [test_data/TD-TC-030933.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030933.json) | `c9118048e62a3722…` | yes |
| [test_data/TD-TC-030729.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step1.auth-only.json) | `b1950da98c46dcdb…` | yes |
| [test_data/TD-TC-030729.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step2.completion.json) | `a8950c7f82e0b91e…` | yes |
| [test_data/TD-TC-030729.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030729.step3.totals.json) | `099c563c3be556db…` | yes |
| [test_data/TD-TC-030768.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step1.auth-only.json) | `5ddcb1960d403564…` | yes |
| [test_data/TD-TC-030768.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step2.completion.json) | `e5de9dafb97e5723…` | yes |
| [test_data/TD-TC-030768.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030768.step3.totals.json) | `0c4a861908790de5…` | yes |
| [test_data/TD-TC-030738.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030738.json) | `dac060467ed60c7b…` | yes |
| [test_data/TD-TC-030626.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030626.step1.purchase.json) | `ebefc18a727f65a3…` | yes |
| [test_data/TD-TC-030626.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030626.step2.reversal.json) | `2ecca38a609c38f8…` | yes |
| [test_data/TD-TC-030642.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030642.step1.purchase.json) | `8332b46947031834…` | yes |
| [test_data/TD-TC-030642.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030642.step2.totals.json) | `07d81f2a1abf26fb…` | yes |
| [test_data/TD-TC-030629.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030629.step1.purchase.json) | `668fe4177795efa3…` | yes |
| [test_data/TD-TC-030629.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030629.step2.reversal.json) | `bdf22a9ce67d093d…` | yes |
| [test_data/TD-TC-030852.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030852.step1.return.json) | `465e76ecbbfba473…` | yes |
| [test_data/TD-TC-030852.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/bank_of_america_direct_debit/test_data/TD-TC-030852.step2.totals.json) | `27500ab628f76a09…` | yes |

The other 435 test data files of the run were read as well, for the checks across test cases (Sequence Number per terminal, identical requests).

| Document | What it is |
|---|---|
| [Result_MD_Folder/ATL105-TD-Validation-Summary.md](Result_MD_Folder/ATL105-TD-Validation-Summary.md) | Summary: every finding with the ATL105 section, PDF page, printed page and exact text, how to check it by hand and the fix |
| [Result_MD_Folder/TC-030628.md](Result_MD_Folder/TC-030628.md) | BR46_TS1_TC3: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-030933.md](Result_MD_Folder/TC-030933.md) | BR46_TS13_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-030729.md](Result_MD_Folder/TC-030729.md) | BR46_TS5_TC26: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-030768.md](Result_MD_Folder/TC-030768.md) | BR46_TS6_TC24: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-030738.md](Result_MD_Folder/TC-030738.md) | BR46_TS5_TC33: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-030626.md](Result_MD_Folder/TC-030626.md) | BR46_TS1_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-030642.md](Result_MD_Folder/TC-030642.md) | BR46_TS1_TC17: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-030629.md](Result_MD_Folder/TC-030629.md) | BR46_TS1_TC4: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-030852.md](Result_MD_Folder/TC-030852.md) | BR46_TS9_TC8: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Manual Validation/TC-030628-Manual-Validation.md](Manual%20Validation/TC-030628-Manual-Validation.md) | BR46_TS1_TC3: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-030933-Manual-Validation.md](Manual%20Validation/TC-030933-Manual-Validation.md) | BR46_TS13_TC1: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-030738-Manual-Validation.md](Manual%20Validation/TC-030738-Manual-Validation.md) | BR46_TS5_TC33: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-030626-Manual-Validation.md](Manual%20Validation/TC-030626-Manual-Validation.md) | BR46_TS1_TC1: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-030629-Manual-Validation.md](Manual%20Validation/TC-030629-Manual-Validation.md) | BR46_TS1_TC4: step-by-step manual validation guide with the ATL105 extracts |

Produced with (from `core-auth-ai-validation-framework/regression-artifact-validator`): `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\bank_of_america_direct_debit --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\bank_of_america_direct_debit" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc`. The validator ran on all 253 test cases of the run; this sheet covers the test cases above.

