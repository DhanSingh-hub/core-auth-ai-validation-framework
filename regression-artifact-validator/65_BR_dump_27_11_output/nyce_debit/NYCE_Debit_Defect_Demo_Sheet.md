# NYCE Debit run 65BR-27-11: defect demo sheet for the BA review

> <!-- ATL105-KB:EASY-READ --> **Easier to read:** [NYCE_Debit_Defect_Sheet_Easy_Read.md](NYCE_Debit_Defect_Sheet_Easy_Read.md) lists only the defects, each with one example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 2026-3 PDF page to check it by hand. This sheet keeps the full technical detail.

## Purpose and scope

This sheet validates the AI-generated run `nyce_debit` (main run, 412 test cases) with the ATL105 validator and the ATL105 v2026-5 knowledge base. It shows what changed since the previous recorded run, every defect the validator finds with all affected test cases, and the actual and expected test data of representative test cases. Every finding was produced by the ATL105 validator from the test case definitions and their test data files, every ATL105 text quoted here was found word for word on its PDF page, and every compendium rule cited was checked against the knowledge base.

| Item | Value |
|---|---|
| Run | [nyce_debit](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/) - MasterCard Credit run of 27 Nov 2026, build `atl105-full-generated-f5ecd1d761` (only this run was used; its files were checked against the run's own MANIFEST.json - see the appendix) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf` |
| Test cases | [TC-022994](#tc-022994), [TC-023447](#tc-023447), [TC-023129](#tc-023129), [TC-023175](#tc-023175), [TC-023142](#tc-023142), [TC-022992](#tc-022992), [TC-023008](#tc-023008), [TC-023451](#tc-023451), [TC-023331](#tc-023331) |
| AI result | FAIL 8 · REVIEW 1 |
| Readiness | 4 `needs_client_input`, 4 `requires_review`, 1 `ready` |

- **TC** = test case: what the test says it will exercise (`test_cases.jsonl`, one test case per line).
- **TD** = test data: the request prepared for transmission to the host (`test_data/TD-TC-....json`).
- **DS** = data segment (Segment 100, 111, ...); **on the wire** = actually included in the transmitted request.
- **Element** = ATL105 data element (Chapter 13); **Table** = Variable Information table in Segment 111 (Appendix I).
- **FAIL** = must be fixed; **BLOCKED** = cannot run until a client or run-time value is supplied; **REVIEW** = to correct or to confirm with BUYPASS.

These are composition defects in the delivered test cases and test data, found by reading them against ATL105 - not observed production failures. No host transactions were executed for this review.

## What changed since the 27-11 run

The same validator (same ATL105 rules) was run on the 27-11 run (`mastercard_Credit_27_11_24`, 839 test cases, 1,440 test data files: FAIL 34 · BLOCKED 804 · REVIEW 1) and on this run (412 test cases, 714 test data files: FAIL 411 · REVIEW 1), so the counts below can be compared. Both runs are recorded in the ATL105 knowledge base (run keys `mastercard_Credit_27_11_24:main:20261127-171107-62a3bc` and `nyce_debit:main:20261130-171355-743b39`). A regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.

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

| Id | Defect | Kind | 27-11 (839 TCs) | this run (412 TCs) | Change |
|---|---|---|---:|---:|---|
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | Test data defect | 28 | 18 | fewer |
| D-09 | A negative test breaks more than the one rule it is meant to break | Test data defect | 3 | 115 | more |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | Test data defect | 11 | 296 | more |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | Test data defect | 4 | 0 | **fixed** |
| C-02 | Negative test premise contradicts ATL105 (the rule it claims to break does not exist) | Test case defect | 0 | 1 | **new** |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | Test case issue to correct | 299 | 146 | fewer |
| Q-02 | Quote is on a different page than cited | Citation issue | 1 | 0 | **fixed** |
| Q-03 | Quote is not word-for-word | Citation issue | 44 | 31 | fewer |
| Q-04 | Citation or device checkpoint from an unrelated section or document | Citation issue | 51 | 1 | fewer |
| I-01 | Terminal Identifier is a generated placeholder | Awaiting client input / run-time value | 838 | 409 | fewer |
| I-04 | EMV chip data is generated, not from a card / simulator | Awaiting client input / run-time value | 243 | 167 | fewer |
| I-05 | Totals Request device versions are generated placeholders | Awaiting client input / run-time value | 74 | 48 | fewer |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | Awaiting client input / run-time value | 102 | 411 | more |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | To confirm with BUYPASS / SME | 49 | 33 | fewer |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | To confirm with BUYPASS / SME | 95 | 0 | **fixed** |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | To confirm with BUYPASS / SME | 10 | 6 | fewer |
| S-05 | Other points to confirm | To confirm with BUYPASS / SME | 86 | 23 | fewer |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | To confirm with BUYPASS / SME | 8 | 6 | fewer |

New in this run: **C-02**. Gone: D-13, Q-02, S-01.

### Declared stand-in values

This run declares its run-time links and client values in `test_data_meta/<file>.meta.json` (`valueSubstitutions`), as its DELIVERY_CONTRACT.md describes: the test data carries a format-valid stand-in and the sidecar names what replaces it. 1,736 findings of checks that only compare the declared stand-in with the test case's placeholder (or with the original step) are reported as I-11 (run-time link) or I-12 (client value) - awaiting values, not defects (decision recorded in the knowledge base); each keeps the validator's own text. The AI review checks one example of each kind ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part E).

| Validator finding | Rule | Declared as | Reported as | Findings |
|---|---|---|---|---:|
| D-06 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 1,144 |
| D-09 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 592 |

## Defects in this sheet

**In the run** = test cases of the whole run (412) with the defect; **shown** = test cases of this sheet. Each defect section lists every affected test case of the run.

| Defect | In the run | Shown | Kind | Defect id | Priority |
|---|---:|---:|---|---|---|
| [1. Other negative tests that break a second rule besides the one under test](#d1) | 115 | 3 | Test data defect | D-09 (also in 27-11 (3 test cases)) | High |
| [2. Totals Request does not match the transactions of the flow](#d2) | 18 | 2 | Test data defect | D-01 (also in 27-11 (28 test cases)) | High |
| [3. Negative tests whose premise is not in ATL105 - the expected decline is not justified](#d3) | 1 | 1 | Test case defect | C-02 (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11)) | High |
| [4. The Terminal Identifier is a generated placeholder, yet the test cases are marked ready](#d4) | 409 | 8 | Awaiting client input / run-time value | I-01 (also in 27-11 (838 test cases)) | High |
| [5. Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)](#d5) | 296 | 5 | Test data defect | D-11 (also in 27-11 (11 test cases)) | High |
| [6. 'Different terminal' negative tests use a terminal BUYPASS does not know](#d6) | 33 | 1 | To confirm with BUYPASS / SME | C-07 (also in 27-11 (49 test cases)) | Medium |
| [7. EMV chip data is generated, not captured from a card or simulator](#d7) | 167 | 7 | Awaiting client input / run-time value | I-04 (also in 27-11 (243 test cases)) | Medium |
| [8. Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)](#d8) | 411 | 8 | Awaiting client input / run-time value | I-12 (also in 27-11 (102 test cases)) | Medium |
| [9. Other points to confirm](#d9) | 23 | 2 | To confirm with BUYPASS / SME | S-05 (also in 27-11 (76 test cases)) | Medium |
| [10. Totals Request device versions are generated placeholders](#d10) | 48 | 4 | Awaiting client input / run-time value | I-05 (also in 27-11 (74 test cases)) | Medium |
| [11. Totals: Authorization Only (AO) bucket after the flow](#d11) | 6 | 2 | To confirm with BUYPASS / SME | S-02 (also in 27-11 (10 test cases)) | Medium |
| [12. Expected Response Code not stated for a step, or several codes accepted](#d12) | 146 | 2 | Test case issue to correct | C-04 (also in 27-11 (299 test cases)) | Medium |
| [13. Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts](#d13) | 6 | 1 | To confirm with BUYPASS / SME | S-06 (also in 27-11 (8 test cases)) | Medium |
| [14. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#d14) | 32 | 1 | Citation issue | Q-03 (also in 27-11 (95 test cases)) | Low |

<a id="d1"></a>

## Defect 1: Other negative tests that break a second rule besides the one under test

**Priority:** High · **Kind:** Test data defect · **Test cases:** 3 shown (115 in the run) · **Defect id:** D-09 (also in 27-11 (3 test cases))

<details><summary>All 115 test cases of the run with this defect (click to expand)</summary>

[TC-022994](#tc-022994), [TC-022995](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L4), [TC-022996](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L5), [TC-022997](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L6), [TC-022998](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L7), [TC-023002](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L11), [TC-023003](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L12), [TC-023012](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L20), [TC-023013](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L21), [TC-023014](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L22), [TC-023015](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L23), [TC-023016](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L24), [TC-023020](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L28), [TC-023021](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L29), [TC-023030](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L37), [TC-023031](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L38), [TC-023032](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L39), [TC-023033](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L40), [TC-023034](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L41), [TC-023038](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L45), [TC-023039](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L46), [TC-023047](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L53), [TC-023048](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L54), [TC-023049](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L55), [TC-023050](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L56), [TC-023051](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L57), [TC-023055](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L61), [TC-023056](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L62), [TC-023064](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L69), [TC-023065](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L70), [TC-023066](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L71), [TC-023067](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L72), [TC-023068](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L73), [TC-023072](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L77), [TC-023073](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L78), [TC-023081](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L85), [TC-023082](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L86), [TC-023083](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L87), [TC-023084](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L88), [TC-023085](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L89), [TC-023089](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L93), [TC-023090](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L94), [TC-023114](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L117), [TC-023115](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L118), [TC-023116](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L119), [TC-023117](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L120), [TC-023127](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L130), [TC-023135](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L138), [TC-023142](#tc-023142), [TC-023159](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L161), [TC-023160](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L162), [TC-023161](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L163), [TC-023162](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L164), [TC-023173](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L175), [TC-023179](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L181), [TC-023198](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L195), [TC-023199](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L196), [TC-023200](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L197), [TC-023201](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L198), [TC-023209](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L206), [TC-023214](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L210), [TC-023233](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L223), [TC-023234](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L224), [TC-023235](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L225), [TC-023236](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L226), [TC-023244](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L234), [TC-023249](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L238), [TC-023268](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L251), [TC-023269](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L252), [TC-023270](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L253), [TC-023271](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L254), [TC-023279](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L262), [TC-023284](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L266), [TC-023303](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L279), [TC-023304](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L280), [TC-023305](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L281), [TC-023306](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L282), [TC-023314](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L290), [TC-023319](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L294), [TC-023326](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L299), [TC-023327](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L300), [TC-023329](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L302), [TC-023335](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L307), [TC-023336](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L308), [TC-023338](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L310), [TC-023344](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L315), [TC-023345](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L316), [TC-023347](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L318), [TC-023352](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L322), [TC-023353](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L323), [TC-023355](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L325), [TC-023360](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L329), [TC-023361](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L330), [TC-023363](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L332), [TC-023368](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L336), [TC-023369](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L337), [TC-023371](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L339), [TC-023408](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L369), [TC-023410](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L371), [TC-023412](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L373), [TC-023414](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L375), [TC-023416](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L377), [TC-023418](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L379), [TC-023445](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L400), [TC-023447](#tc-023447), [TC-023448](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L402), [TC-023449](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L403), [TC-023450](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L404), [TC-023452](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L406), [TC-023453](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L407), [TC-023454](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L408), [TC-023455](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L409), [TC-023458](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L410), [TC-023459](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L411), [TC-023460](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L412)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-022994](#tc-022994) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L3)) | `needs_client_input` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-022994.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step1.purchase.json), [TD-TC-022994.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step2.reversal.json) |
| [TC-023447](#tc-023447) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L401)) | `needs_client_input` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-023447.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023447.json) |
| [TC-023142](#tc-023142) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L144)) | `needs_client_input` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 NYCE Debit card (transaction not supported) -> declined | [TD-TC-023142.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023142.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-022994 | 1 | [TD-TC-022994.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-022994 | 2 | [TD-TC-022994.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8011` | Prompt Code is not valid |
| TC-023447 | 1 | [TD-TC-023447.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023447.json#L10) → `Standard Message Data Segment → PromptCode` | `E011` | Prompt Code is not valid |
| TC-023447 | 1 | [TD-TC-023447.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023447.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `(empty)` | The card data is empty (Card Discretionary Block Data) |
| TC-023142 | 1 | [TD-TC-023142.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023142.json#L10) → `Standard Message Data Segment → PromptCode` | `C011` | Prompt Code is not valid |

### Expected behavior

- A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.
- A value that meets: Transaction Type '8' = Purchase reversal; Card Type '011' = see Appendix E.
- A value that meets: Transaction Type 'E' = Balance Inquiry; Card Type '011' = see Appendix E.
- Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.
- A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '011' = see Appendix E.

### Why this is a defect

- '0011' has Card Type '011', not 020 (Credit).
- This balance inquiry must carry the data read from the card (entry mode 07 = contactless chip read), but Card Discretionary Block Data is empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here.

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
- Element 2 Account Number (Chapter 13), PDF p.364 (printed 13-24): "a variable length (up to 24 alphanumeric bytes) Account Number" ([ATL105 text line 21375](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21375))
- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.371 (printed 13-31): "If the Account Number is obtained from a Track 2 card reader, instead of being manually keyed, the Account Number and Card Discretionary Block Data should consist of all data read from the card between, but not including, the Start Sentinel and End Sentinel." ([ATL105 text line 21708](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21708))
- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.371 (printed 13-31): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." ([ATL105 text line 21712](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21712))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "C Mail/Phone Reversal Mail/Telephone reversal/void" ([ATL105 text line 29437](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29437))

**Test data excerpt - [TC-022994](#tc-022994), step 1, `TD-TC-022994.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.
```

<a id="d2"></a>

## Defect 2: Totals Request does not match the transactions of the flow

**Priority:** High · **Kind:** Test data defect · **Test cases:** 2 shown (18 in the run) · **Defect id:** D-01 (also in 27-11 (28 test cases))

<details><summary>All 18 test cases of the run with this defect (click to expand)</summary>

[TC-023129](#tc-023129), [TC-023130](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L133), [TC-023175](#tc-023175), [TC-023176](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L178), [TC-023211](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L208), [TC-023212](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L209), [TC-023246](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L236), [TC-023247](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L237), [TC-023281](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L264), [TC-023282](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L265), [TC-023316](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L292), [TC-023317](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L293), [TC-023330](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L303), [TC-023339](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L311), [TC-023348](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L319), [TC-023356](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L326), [TC-023364](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L333), [TC-023372](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L340)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-023129](#tc-023129) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L132)) | `requires_review` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-023129.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step1.auth-only.json), [TD-TC-023129.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step2.completion.json), [TD-TC-023129.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step3.totals.json) |
| [TC-023175](#tc-023175) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L177)) | `requires_review` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-023175.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step1.auth-only.json), [TD-TC-023175.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step2.completion.json), [TD-TC-023175.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-023129 | 3 | [TD-TC-023129.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-023175 | 3 | [TD-TC-023175.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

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

**Test data excerpt - [TC-023129](#tc-023129), step 3, `TD-TC-023129.step3.totals.json` (selected fields, actual then expected):**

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

[TC-023142](#tc-023142)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-023142](#tc-023142) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L144)) | `needs_client_input` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 NYCE Debit card (transaction not supported) -> declined | [TD-TC-023142.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023142.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-023142 | - | test case record [test_cases.jsonl line 144](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L144) → `test_objective` | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 NYCE Debit card (transaction not supported) -> declined`; expected Response Code `1` | The rule this negative test claims to break is not in ATL105 |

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

**Test data excerpt - [TC-023142](#tc-023142), step 1, `TD-TC-023142.json` (selected fields, actual then expected):**

```jsonc
// actual - line 2
"Financial Transaction Request": {
// expected
"Financial Transaction Request": {  // C-02: no change to the request - what must change is the test (its premise and the expected decline); see the finding
```

<a id="d4"></a>

## Defect 4: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready

**Priority:** High · **Kind:** Awaiting client input / run-time value · **Test cases:** 8 shown (409 in the run) · **Defect id:** I-01 (also in 27-11 (838 test cases))

<details><summary>All 409 test cases of the run with this defect (click to expand)</summary>

[TC-022992](#tc-022992), [TC-022993](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L2), [TC-022994](#tc-022994), [TC-022995](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L4), [TC-022996](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L5), [TC-022997](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L6), [TC-022998](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L7), [TC-022999](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L8), [TC-023000](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L9), [TC-023001](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L10), [TC-023002](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L11), [TC-023003](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L12), [TC-023004](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L13), [TC-023005](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L14), [TC-023006](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L15), [TC-023007](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L16), [TC-023008](#tc-023008), [TC-023009](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L18), [TC-023011](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L19), [TC-023012](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L20), [TC-023013](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L21), [TC-023014](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L22), [TC-023015](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L23), [TC-023016](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L24), [TC-023017](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L25), [TC-023018](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L26), [TC-023019](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L27), [TC-023020](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L28), [TC-023021](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L29), [TC-023022](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L30), [TC-023023](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L31), [TC-023024](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L32), [TC-023025](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L33), [TC-023026](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L34), [TC-023027](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L35), [TC-023029](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L36), [TC-023030](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L37), [TC-023031](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L38), [TC-023032](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L39), [TC-023033](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L40), [TC-023034](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L41), [TC-023035](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L42), [TC-023036](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L43), [TC-023037](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L44), [TC-023038](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L45), [TC-023039](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L46), [TC-023040](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L47), [TC-023041](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L48), [TC-023042](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L49), [TC-023043](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L50), [TC-023044](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L51), [TC-023046](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L52), [TC-023047](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L53), [TC-023048](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L54), [TC-023049](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L55), [TC-023050](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L56), [TC-023051](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L57), [TC-023052](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L58), [TC-023053](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L59), [TC-023054](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L60), [TC-023055](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L61), [TC-023056](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L62), [TC-023057](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L63), [TC-023058](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L64), [TC-023059](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L65), [TC-023060](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L66), [TC-023061](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L67), [TC-023063](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L68), [TC-023064](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L69), [TC-023065](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L70), [TC-023066](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L71), [TC-023067](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L72), [TC-023068](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L73), [TC-023069](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L74), [TC-023070](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L75), [TC-023071](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L76), [TC-023072](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L77), [TC-023073](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L78), [TC-023074](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L79), [TC-023075](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L80), [TC-023076](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L81), [TC-023077](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L82), [TC-023078](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L83), [TC-023080](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L84), [TC-023081](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L85), [TC-023082](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L86), [TC-023083](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L87), [TC-023084](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L88), [TC-023085](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L89), [TC-023086](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L90), [TC-023087](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L91), [TC-023088](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L92), [TC-023089](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L93), [TC-023090](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L94), [TC-023091](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L95), [TC-023092](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L96), [TC-023093](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L97), [TC-023094](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L98), [TC-023095](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L99), [TC-023097](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L100), [TC-023098](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L101), [TC-023099](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L102), [TC-023100](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L103), [TC-023101](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L104), [TC-023102](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L105), [TC-023103](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L106), [TC-023104](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L107), [TC-023105](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L108), [TC-023106](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L109), [TC-023107](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L110), [TC-023108](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L111), [TC-023109](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L112), [TC-023110](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L113), [TC-023111](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L114), [TC-023112](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L115), [TC-023113](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L116), [TC-023114](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L117), [TC-023115](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L118), [TC-023116](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L119), [TC-023117](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L120), [TC-023118](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L121), [TC-023119](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L122), [TC-023120](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L123), [TC-023121](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L124), [TC-023122](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L125), [TC-023123](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L126), [TC-023124](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L127), [TC-023125](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L128), [TC-023126](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L129), [TC-023127](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L130), [TC-023128](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L131), [TC-023129](#tc-023129), [TC-023130](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L133), [TC-023131](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L134), [TC-023132](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L135), [TC-023133](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L136), [TC-023134](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L137), [TC-023135](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L138), [TC-023136](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L139), [TC-023137](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L140), [TC-023139](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L141), [TC-023140](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L142), [TC-023141](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L143), [TC-023142](#tc-023142), [TC-023143](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L145), [TC-023144](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L146), [TC-023145](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L147), [TC-023146](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L148), [TC-023147](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L149), [TC-023148](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L150), [TC-023149](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L151), [TC-023150](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L152), [TC-023151](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L153), [TC-023152](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L154), [TC-023153](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L155), [TC-023154](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L156), [TC-023155](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L157), [TC-023156](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L158), [TC-023157](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L159), [TC-023158](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L160), [TC-023159](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L161), [TC-023160](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L162), [TC-023161](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L163), [TC-023162](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L164), [TC-023163](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L165), [TC-023164](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L166), [TC-023165](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L167), [TC-023166](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L168), [TC-023167](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L169), [TC-023168](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L170), [TC-023169](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L171), [TC-023170](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L172), [TC-023171](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L173), [TC-023172](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L174), [TC-023173](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L175), [TC-023174](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L176), [TC-023175](#tc-023175), [TC-023176](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L178), [TC-023177](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L179), [TC-023178](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L180), [TC-023179](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L181), [TC-023180](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L182), [TC-023181](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L183), [TC-023183](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L184), [TC-023184](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L185), [TC-023186](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L186), [TC-023187](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L187), [TC-023188](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L188), [TC-023189](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L189), [TC-023190](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L190), [TC-023192](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L191), [TC-023193](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L192), [TC-023194](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L193), [TC-023195](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L194), [TC-023198](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L195), [TC-023199](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L196), [TC-023200](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L197), [TC-023201](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L198), [TC-023202](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L199), [TC-023203](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L200), [TC-023204](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L201), [TC-023205](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L202), [TC-023206](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L203), [TC-023207](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L204), [TC-023208](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L205), [TC-023209](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L206), [TC-023210](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L207), [TC-023211](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L208), [TC-023212](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L209), [TC-023214](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L210), [TC-023215](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L211), [TC-023216](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L212), [TC-023219](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L213), [TC-023221](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L214), [TC-023222](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L215), [TC-023223](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L216), [TC-023224](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L217), [TC-023225](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L218), [TC-023227](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L219), [TC-023228](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L220), [TC-023229](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L221), [TC-023230](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L222), [TC-023233](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L223), [TC-023234](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L224), [TC-023235](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L225), [TC-023236](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L226), [TC-023237](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L227), [TC-023238](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L228), [TC-023239](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L229), [TC-023240](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L230), [TC-023241](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L231), [TC-023242](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L232), [TC-023243](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L233), [TC-023244](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L234), [TC-023245](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L235), [TC-023246](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L236), [TC-023247](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L237), [TC-023249](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L238), [TC-023250](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L239), [TC-023251](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L240), [TC-023254](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L241), [TC-023256](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L242), [TC-023257](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L243), [TC-023258](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L244), [TC-023259](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L245), [TC-023260](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L246), [TC-023262](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L247), [TC-023263](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L248), [TC-023264](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L249), [TC-023265](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L250) and 159 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-022994](#tc-022994) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L3)) | `needs_client_input` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-022994.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step1.purchase.json), [TD-TC-022994.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step2.reversal.json) |
| [TC-023447](#tc-023447) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L401)) | `needs_client_input` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-023447.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023447.json) |
| [TC-023129](#tc-023129) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L132)) | `requires_review` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-023129.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step1.auth-only.json), [TD-TC-023129.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step2.completion.json), [TD-TC-023129.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step3.totals.json) |
| [TC-023175](#tc-023175) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L177)) | `requires_review` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-023175.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step1.auth-only.json), [TD-TC-023175.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step2.completion.json), [TD-TC-023175.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step3.totals.json) |
| [TC-023142](#tc-023142) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L144)) | `needs_client_input` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 NYCE Debit card (transaction not supported) -> declined | [TD-TC-023142.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023142.json) |
| [TC-022992](#tc-022992) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-022992.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step1.purchase.json), [TD-TC-022992.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step2.reversal.json) |
| [TC-023008](#tc-023008) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L17)) | `requires_review` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-023008.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023008.step1.purchase.json), [TD-TC-023008.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023008.step2.totals.json) |
| [TC-023331](#tc-023331) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L304)) | `requires_review` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-023331.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step1.return.json), [TD-TC-023331.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-022994 | - | [TD-TC-022994.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step1.purchase.json#L9), [TD-TC-022994.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-023447 | - | [TD-TC-023447.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023447.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-023129 | - | [TD-TC-023129.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step1.auth-only.json#L9), [TD-TC-023129.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-023175 | - | [TD-TC-023175.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step1.auth-only.json#L9), [TD-TC-023175.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-023142 | - | [TD-TC-023142.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023142.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-022992 | - | [TD-TC-022992.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step1.purchase.json#L9), [TD-TC-022992.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-023008 | - | [TD-TC-023008.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023008.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-023331 | - | [TD-TC-023331.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |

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

**Test data excerpt - [TC-022994](#tc-022994), step 1, `TD-TC-022994.step1.purchase.json` (selected fields, actual then expected):**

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

**Priority:** High · **Kind:** Test data defect · **Test cases:** 5 shown (296 in the run) · **Defect id:** D-11 (also in 27-11 (11 test cases))

<details><summary>All 296 test cases of the run with this defect (click to expand)</summary>

[TC-022992](#tc-022992), [TC-022993](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L2), [TC-022999](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L8), [TC-023000](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L9), [TC-023001](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L10), [TC-023004](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L13), [TC-023005](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L14), [TC-023006](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L15), [TC-023007](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L16), [TC-023008](#tc-023008), [TC-023009](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L18), [TC-023011](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L19), [TC-023017](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L25), [TC-023018](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L26), [TC-023019](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L27), [TC-023022](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L30), [TC-023023](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L31), [TC-023024](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L32), [TC-023025](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L33), [TC-023026](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L34), [TC-023027](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L35), [TC-023029](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L36), [TC-023035](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L42), [TC-023036](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L43), [TC-023037](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L44), [TC-023040](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L47), [TC-023041](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L48), [TC-023042](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L49), [TC-023043](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L50), [TC-023044](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L51), [TC-023046](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L52), [TC-023052](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L58), [TC-023053](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L59), [TC-023054](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L60), [TC-023057](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L63), [TC-023058](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L64), [TC-023059](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L65), [TC-023060](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L66), [TC-023061](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L67), [TC-023063](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L68), [TC-023069](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L74), [TC-023070](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L75), [TC-023071](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L76), [TC-023074](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L79), [TC-023075](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L80), [TC-023076](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L81), [TC-023077](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L82), [TC-023078](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L83), [TC-023080](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L84), [TC-023086](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L90), [TC-023087](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L91), [TC-023088](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L92), [TC-023091](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L95), [TC-023092](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L96), [TC-023093](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L97), [TC-023094](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L98), [TC-023095](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L99), [TC-023097](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L100), [TC-023098](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L101), [TC-023099](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L102), [TC-023100](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L103), [TC-023101](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L104), [TC-023102](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L105), [TC-023103](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L106), [TC-023104](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L107), [TC-023105](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L108), [TC-023106](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L109), [TC-023107](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L110), [TC-023108](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L111), [TC-023109](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L112), [TC-023110](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L113), [TC-023111](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L114), [TC-023112](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L115), [TC-023113](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L116), [TC-023118](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L121), [TC-023119](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L122), [TC-023120](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L123), [TC-023121](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L124), [TC-023122](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L125), [TC-023123](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L126), [TC-023124](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L127), [TC-023125](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L128), [TC-023126](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L129), [TC-023128](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L131), [TC-023129](#tc-023129), [TC-023130](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L133), [TC-023131](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L134), [TC-023132](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L135), [TC-023133](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L136), [TC-023134](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L137), [TC-023136](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L139), [TC-023137](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L140), [TC-023139](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L141), [TC-023140](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L142), [TC-023141](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L143), [TC-023143](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L145), [TC-023144](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L146), [TC-023145](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L147), [TC-023146](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L148), [TC-023147](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L149), [TC-023148](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L150), [TC-023149](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L151), [TC-023150](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L152), [TC-023151](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L153), [TC-023152](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L154), [TC-023153](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L155), [TC-023154](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L156), [TC-023155](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L157), [TC-023156](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L158), [TC-023157](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L159), [TC-023158](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L160), [TC-023163](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L165), [TC-023164](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L166), [TC-023165](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L167), [TC-023166](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L168), [TC-023167](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L169), [TC-023168](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L170), [TC-023169](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L171), [TC-023170](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L172), [TC-023171](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L173), [TC-023172](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L174), [TC-023174](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L176), [TC-023175](#tc-023175), [TC-023176](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L178), [TC-023177](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L179), [TC-023178](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L180), [TC-023180](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L182), [TC-023181](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L183), [TC-023183](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L184), [TC-023184](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L185), [TC-023186](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L186), [TC-023187](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L187), [TC-023188](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L188), [TC-023189](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L189), [TC-023190](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L190), [TC-023192](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L191), [TC-023193](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L192), [TC-023194](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L193), [TC-023195](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L194), [TC-023202](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L199), [TC-023203](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L200), [TC-023204](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L201), [TC-023205](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L202), [TC-023206](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L203), [TC-023207](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L204), [TC-023208](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L205), [TC-023210](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L207), [TC-023211](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L208), [TC-023212](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L209), [TC-023215](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L211), [TC-023216](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L212), [TC-023219](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L213), [TC-023221](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L214), [TC-023222](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L215), [TC-023223](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L216), [TC-023224](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L217), [TC-023225](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L218), [TC-023227](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L219), [TC-023228](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L220), [TC-023229](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L221), [TC-023230](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L222), [TC-023237](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L227), [TC-023238](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L228), [TC-023239](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L229), [TC-023240](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L230), [TC-023241](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L231), [TC-023242](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L232), [TC-023243](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L233), [TC-023245](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L235), [TC-023246](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L236), [TC-023247](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L237), [TC-023250](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L239), [TC-023251](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L240), [TC-023254](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L241), [TC-023256](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L242), [TC-023257](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L243), [TC-023258](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L244), [TC-023259](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L245), [TC-023260](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L246), [TC-023262](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L247), [TC-023263](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L248), [TC-023264](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L249), [TC-023265](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L250), [TC-023272](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L255), [TC-023273](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L256), [TC-023274](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L257), [TC-023275](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L258), [TC-023276](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L259), [TC-023277](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L260), [TC-023278](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L261), [TC-023280](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L263), [TC-023281](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L264), [TC-023282](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L265), [TC-023285](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L267), [TC-023286](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L268), [TC-023289](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L269), [TC-023291](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L270), [TC-023292](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L271), [TC-023293](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L272), [TC-023294](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L273), [TC-023295](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L274), [TC-023297](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L275), [TC-023298](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L276), [TC-023299](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L277), [TC-023300](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L278), [TC-023307](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L283), [TC-023308](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L284), [TC-023309](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L285), [TC-023310](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L286), [TC-023311](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L287), [TC-023312](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L288), [TC-023313](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L289), [TC-023315](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L291), [TC-023316](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L292), [TC-023317](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L293), [TC-023320](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L295), [TC-023321](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L296), [TC-023324](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L297), [TC-023325](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L298), [TC-023328](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L301), [TC-023330](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L303), [TC-023331](#tc-023331), [TC-023332](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L305), [TC-023334](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L306), [TC-023337](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L309), [TC-023339](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L311), [TC-023340](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L312), [TC-023341](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L313), [TC-023343](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L314), [TC-023346](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L317), [TC-023348](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L319), [TC-023349](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L320), [TC-023351](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L321), [TC-023354](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L324), [TC-023356](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L326), [TC-023357](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L327), [TC-023359](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L328), [TC-023362](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L331), [TC-023364](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L333), [TC-023365](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L334), [TC-023367](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L335), [TC-023370](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L338), [TC-023372](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L340), [TC-023373](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L341), [TC-023375](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L342), [TC-023376](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L343), [TC-023377](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L344), [TC-023379](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L345), [TC-023380](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L346), [TC-023381](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L347) and 46 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-023129](#tc-023129) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L132)) | `requires_review` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-023129.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step1.auth-only.json), [TD-TC-023129.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step2.completion.json), [TD-TC-023129.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step3.totals.json) |
| [TC-023175](#tc-023175) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L177)) | `requires_review` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-023175.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step1.auth-only.json), [TD-TC-023175.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step2.completion.json), [TD-TC-023175.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step3.totals.json) |
| [TC-022992](#tc-022992) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-022992.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step1.purchase.json), [TD-TC-022992.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step2.reversal.json) |
| [TC-023008](#tc-023008) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L17)) | `requires_review` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-023008.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023008.step1.purchase.json), [TD-TC-023008.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023008.step2.totals.json) |
| [TC-023331](#tc-023331) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L304)) | `requires_review` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-023331.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step1.return.json), [TD-TC-023331.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-023129 | 1 | [TD-TC-023129.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3011` | Prompt Code is not valid |
| TC-023129 | 2 | [TD-TC-023129.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-023129 | 3 | [TD-TC-023129.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | `DB  ` | Card Label (Totals) is not valid |
| TC-023175 | 1 | [TD-TC-023175.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3011` | Prompt Code is not valid |
| TC-023175 | 2 | [TD-TC-023175.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-023175 | 3 | [TD-TC-023175.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | `DB  ` | Card Label (Totals) is not valid |
| TC-022992 | 1 | [TD-TC-022992.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-022992 | 2 | [TD-TC-022992.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8011` | Prompt Code is not valid |
| TC-023008 | 1 | [TD-TC-023008.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023008.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-023008 | 2 | [TD-TC-023008.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023008.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `DB  ` | Card Label (Totals) is not valid |
| TC-023331 | 1 | [TD-TC-023331.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | `7011` | Prompt Code is not valid |
| TC-023331 | 2 | [TD-TC-023331.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `DB  ` | Card Label (Totals) is not valid |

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

**Test data excerpt - [TC-023129](#tc-023129), step 1, `TD-TC-023129.step1.auth-only.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '011' = see Appendix E.
```

<a id="d6"></a>

## Defect 6: 'Different terminal' negative tests use a terminal BUYPASS does not know

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (33 in the run) · **Defect id:** C-07 (also in 27-11 (49 test cases))

<details><summary>All 33 test cases of the run with this defect (click to expand)</summary>

[TC-022995](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L4), [TC-022998](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L7), [TC-023013](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L21), [TC-023016](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L24), [TC-023031](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L38), [TC-023034](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L41), [TC-023048](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L54), [TC-023051](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L57), [TC-023065](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L70), [TC-023068](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L73), [TC-023082](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L86), [TC-023085](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L89), [TC-023115](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L118), [TC-023117](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L120), [TC-023160](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L162), [TC-023162](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L164), [TC-023199](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L196), [TC-023201](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L198), [TC-023234](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L224), [TC-023236](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L226), [TC-023269](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L252), [TC-023271](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L254), [TC-023304](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L280), [TC-023306](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L282), [TC-023327](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L300), [TC-023336](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L308), [TC-023345](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L316), [TC-023353](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L323), [TC-023361](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L330), [TC-023369](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L337), [TC-023451](#tc-023451), [TC-023452](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L406), [TC-023453](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L407)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-023451](#tc-023451) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L405)) | `ready` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined | required segment 100 Standard Message Data Segment omitted | [TD-TC-023451.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023451.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-023451 | 1 | [TD-TC-023451.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023451.json) → `Standard Message Data Segment → TerminalIdentifier` | `None` | The 'different terminal' is a generated value not set up at BUYPASS |

### Expected behavior

- Use a second real terminal of the same merchant.

### Why it matters

- Step 1 uses the generated Terminal Identifier 'None' (method deliberate_violation_missing_segment). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.

**BA explanation:** "To prove that a follow-on from another device is declined, the other device must be a real terminal of the same merchant. With a made-up terminal the decline only proves that unknown terminals are rejected."

### Acceptance criteria

- The follow-on step uses a second real Terminal Identifier of the same merchant, assigned by BUYPASS.

**Specification reference (ATL105, word for word):**

- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "The Terminal Identifier must be assigned by and set up at BUYPASS." ([ATL105 text line 23795](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23795))
- Section 2.3.1 Time-out by Customer's Host/Controller/POS System, PDF p.40 (printed 2-5): "A TOR must be sent from the same device as the original financial transaction request that resulted in the TOR." ([ATL105 text line 2181](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L2181))

<a id="d7"></a>

## Defect 7: EMV chip data is generated, not captured from a card or simulator

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 7 shown (167 in the run) · **Defect id:** I-04 (also in 27-11 (243 test cases))

<details><summary>All 167 test cases of the run with this defect (click to expand)</summary>

[TC-022992](#tc-022992), [TC-022993](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L2), [TC-022994](#tc-022994), [TC-022995](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L4), [TC-022996](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L5), [TC-022997](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L6), [TC-022998](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L7), [TC-022999](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L8), [TC-023000](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L9), [TC-023001](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L10), [TC-023002](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L11), [TC-023003](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L12), [TC-023004](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L13), [TC-023005](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L14), [TC-023006](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L15), [TC-023007](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L16), [TC-023008](#tc-023008), [TC-023009](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L18), [TC-023011](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L19), [TC-023012](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L20), [TC-023013](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L21), [TC-023014](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L22), [TC-023015](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L23), [TC-023016](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L24), [TC-023017](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L25), [TC-023018](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L26), [TC-023019](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L27), [TC-023020](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L28), [TC-023021](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L29), [TC-023022](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L30), [TC-023023](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L31), [TC-023024](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L32), [TC-023025](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L33), [TC-023026](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L34), [TC-023027](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L35), [TC-023097](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L100), [TC-023098](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L101), [TC-023099](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L102), [TC-023100](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L103), [TC-023101](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L104), [TC-023102](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L105), [TC-023103](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L106), [TC-023104](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L107), [TC-023105](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L108), [TC-023106](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L109), [TC-023107](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L110), [TC-023108](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L111), [TC-023109](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L112), [TC-023110](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L113), [TC-023111](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L114), [TC-023112](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L115), [TC-023113](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L116), [TC-023114](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L117), [TC-023115](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L118), [TC-023116](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L119), [TC-023117](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L120), [TC-023118](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L121), [TC-023119](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L122), [TC-023120](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L123), [TC-023121](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L124), [TC-023122](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L125), [TC-023123](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L126), [TC-023124](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L127), [TC-023125](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L128), [TC-023126](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L129), [TC-023127](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L130), [TC-023128](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L131), [TC-023129](#tc-023129), [TC-023130](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L133), [TC-023131](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L134), [TC-023132](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L135), [TC-023133](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L136), [TC-023134](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L137), [TC-023135](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L138), [TC-023136](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L139), [TC-023137](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L140), [TC-023139](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L141), [TC-023140](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L142), [TC-023141](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L143), [TC-023143](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L145), [TC-023144](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L146), [TC-023145](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L147), [TC-023146](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L148), [TC-023147](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L149), [TC-023148](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L150), [TC-023149](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L151), [TC-023150](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L152), [TC-023151](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L153), [TC-023152](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L154), [TC-023153](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L155), [TC-023154](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L156), [TC-023155](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L157), [TC-023156](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L158), [TC-023157](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L159), [TC-023158](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L160), [TC-023159](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L161), [TC-023160](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L162), [TC-023161](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L163), [TC-023162](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L164), [TC-023163](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L165), [TC-023164](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L166), [TC-023165](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L167), [TC-023166](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L168), [TC-023167](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L169), [TC-023168](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L170), [TC-023169](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L171), [TC-023170](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L172), [TC-023171](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L173), [TC-023172](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L174), [TC-023173](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L175), [TC-023174](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L176), [TC-023175](#tc-023175), [TC-023176](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L178), [TC-023177](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L179), [TC-023178](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L180), [TC-023179](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L181), [TC-023180](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L182), [TC-023181](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L183), [TC-023183](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L184), [TC-023324](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L297), [TC-023325](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L298), [TC-023326](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L299), [TC-023327](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L300), [TC-023328](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L301), [TC-023329](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L302), [TC-023330](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L303), [TC-023331](#tc-023331), [TC-023332](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L305), [TC-023334](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L306), [TC-023335](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L307), [TC-023336](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L308), [TC-023337](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L309), [TC-023338](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L310), [TC-023339](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L311), [TC-023340](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L312), [TC-023341](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L313), [TC-023375](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L342), [TC-023376](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L343), [TC-023377](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L344), [TC-023379](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L345), [TC-023380](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L346), [TC-023381](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L347), [TC-023395](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L356), [TC-023396](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L357), [TC-023401](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L362), [TC-023402](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L363), [TC-023407](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L368), [TC-023408](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L369), [TC-023409](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L370), [TC-023410](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L371), [TC-023419](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L380), [TC-023420](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L381), [TC-023422](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L382), [TC-023423](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L383), [TC-023433](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L388), [TC-023434](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L389), [TC-023439](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L394), [TC-023440](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L395), [TC-023445](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L400), [TC-023447](#tc-023447), [TC-023448](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L402), [TC-023450](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L404), [TC-023453](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L407), [TC-023454](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L408), [TC-023455](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L409), [TC-023458](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L410), [TC-023459](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L411)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-022994](#tc-022994) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L3)) | `needs_client_input` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-022994.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step1.purchase.json), [TD-TC-022994.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step2.reversal.json) |
| [TC-023447](#tc-023447) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L401)) | `needs_client_input` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-023447.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023447.json) |
| [TC-023129](#tc-023129) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L132)) | `requires_review` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-023129.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step1.auth-only.json), [TD-TC-023129.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step2.completion.json), [TD-TC-023129.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step3.totals.json) |
| [TC-023175](#tc-023175) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L177)) | `requires_review` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-023175.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step1.auth-only.json), [TD-TC-023175.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step2.completion.json), [TD-TC-023175.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step3.totals.json) |
| [TC-022992](#tc-022992) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-022992.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step1.purchase.json), [TD-TC-022992.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step2.reversal.json) |
| [TC-023008](#tc-023008) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L17)) | `requires_review` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-023008.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023008.step1.purchase.json), [TD-TC-023008.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023008.step2.totals.json) |
| [TC-023331](#tc-023331) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L304)) | `requires_review` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-023331.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step1.return.json), [TD-TC-023331.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-022994 | - | [TD-TC-022994.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-022994 | - | [TD-TC-022994.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=946CDE98F83D6682, 9F36=1776, 9F37=F3D47D5C, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-023447 | - | [TD-TC-023447.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023447.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-023447 | - | [TD-TC-023447.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023447.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=721E33C3C845FC89, 9F36=6F39, 9F37=9694D928, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-023447 | - | [TD-TC-023447.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023447.json#L54) → `EMV Request Data Segment → EMVChipData` | `22 tags, CVM 9F34 = 5E0302` | Contactless chip data reuses the contact tag set |
| TC-023129 | - | [TD-TC-023129.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-023129 | - | [TD-TC-023129.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=8011CB9A7E646373, 9F36=8258, 9F37=CA78F168, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-023175 | - | [TD-TC-023175.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-023175 | - | [TD-TC-023175.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=4BFB1454239399FF, 9F36=6A86, 9F37=4B1E0A4D, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-023175 | - | [TD-TC-023175.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `22 tags, CVM 9F34 = 5E0302` | Contactless chip data reuses the contact tag set |
| TC-022992 | - | [TD-TC-022992.step1.purchase.json line 56](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step1.purchase.json#L56) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-022992 | - | [TD-TC-022992.step1.purchase.json line 59](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step1.purchase.json#L59) → `EMV Request Data Segment → EMVChipData` | `9F26=EFDB5D8C1C32BAE1, 9F36=90D2, 9F37=1388982E, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-023008 | - | [TD-TC-023008.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023008.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-023008 | - | [TD-TC-023008.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023008.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=E06B2EE065D41DB4, 9F36=4772, 9F37=0DE18368, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-023331 | - | [TD-TC-023331.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-023331 | - | [TD-TC-023331.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=4CC44AB7108B064F, 9F36=E8CE, 9F37=89A58400, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |

### Expected behavior

- Confirm the checksum of the host's current CA Public Key file before execution.
- Produce the chip data with a card simulator / HSM before execution.
- Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace.

### Why it matters

- The format is right (25 digits), but the value must be the checksum received in the device's last CA Public Key File Load; the test case marks it as a configured test-data value.
- ATL105 requires the exact values from the card-to-terminal interface; generated values cannot be authenticated by the issuer.
- The contactless request carries the same tags as the contact requests and no contactless-specific tag (9F6E, 9F6D, 9F7C, 9F66). ATL105 Appendix R lists an example only, so this cannot be decided from the spec.

**BA explanation:** "Cryptogram, counters and terminal results in the chip data are generated values. The issuer cannot validate them, so the test needs chip data from the client's test card or simulator."

### Acceptance criteria

- Element 190 comes from the client's test card or simulator; the CA Public Key checksum comes from the current key load.

**Specification reference (ATL105, word for word):**

- Element 187 CA Public Key File Checksum (Chapter 13), PDF p.477 (printed 13-137): "Once received, the checksum must be used for all subsequent EMV transaction requests from this device." ([ATL105 text line 26381](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L26381))
- Element 190 EMV Chip Data (Chapter 13), PDF p.478 (printed 13-138): "All data elements must contain the exact values that were present on the card to terminal interface." ([ATL105 text line 26438](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L26438))
- Appendix R. EMV Chip Data Example, PDF p.697 (printed Appendix R-1): "The below table does not contain complete list of tags." ([ATL105 text line 37728](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L37728))

<a id="d8"></a>

## Defect 8: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 8 shown (411 in the run) · **Defect id:** I-12 (also in 27-11 (102 test cases))

<details><summary>All 411 test cases of the run with this defect (click to expand)</summary>

[TC-022992](#tc-022992), [TC-022993](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L2), [TC-022994](#tc-022994), [TC-022995](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L4), [TC-022996](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L5), [TC-022997](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L6), [TC-022998](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L7), [TC-022999](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L8), [TC-023000](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L9), [TC-023001](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L10), [TC-023002](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L11), [TC-023003](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L12), [TC-023004](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L13), [TC-023005](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L14), [TC-023006](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L15), [TC-023007](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L16), [TC-023008](#tc-023008), [TC-023009](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L18), [TC-023011](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L19), [TC-023012](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L20), [TC-023013](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L21), [TC-023014](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L22), [TC-023015](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L23), [TC-023016](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L24), [TC-023017](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L25), [TC-023018](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L26), [TC-023019](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L27), [TC-023020](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L28), [TC-023021](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L29), [TC-023022](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L30), [TC-023023](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L31), [TC-023024](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L32), [TC-023025](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L33), [TC-023026](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L34), [TC-023027](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L35), [TC-023029](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L36), [TC-023030](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L37), [TC-023031](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L38), [TC-023032](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L39), [TC-023033](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L40), [TC-023034](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L41), [TC-023035](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L42), [TC-023036](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L43), [TC-023037](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L44), [TC-023038](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L45), [TC-023039](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L46), [TC-023040](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L47), [TC-023041](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L48), [TC-023042](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L49), [TC-023043](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L50), [TC-023044](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L51), [TC-023046](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L52), [TC-023047](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L53), [TC-023048](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L54), [TC-023049](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L55), [TC-023050](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L56), [TC-023051](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L57), [TC-023052](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L58), [TC-023053](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L59), [TC-023054](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L60), [TC-023055](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L61), [TC-023056](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L62), [TC-023057](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L63), [TC-023058](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L64), [TC-023059](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L65), [TC-023060](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L66), [TC-023061](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L67), [TC-023063](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L68), [TC-023064](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L69), [TC-023065](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L70), [TC-023066](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L71), [TC-023067](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L72), [TC-023068](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L73), [TC-023069](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L74), [TC-023070](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L75), [TC-023071](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L76), [TC-023072](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L77), [TC-023073](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L78), [TC-023074](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L79), [TC-023075](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L80), [TC-023076](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L81), [TC-023077](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L82), [TC-023078](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L83), [TC-023080](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L84), [TC-023081](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L85), [TC-023082](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L86), [TC-023083](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L87), [TC-023084](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L88), [TC-023085](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L89), [TC-023086](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L90), [TC-023087](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L91), [TC-023088](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L92), [TC-023089](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L93), [TC-023090](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L94), [TC-023091](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L95), [TC-023092](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L96), [TC-023093](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L97), [TC-023094](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L98), [TC-023095](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L99), [TC-023097](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L100), [TC-023098](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L101), [TC-023099](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L102), [TC-023100](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L103), [TC-023101](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L104), [TC-023102](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L105), [TC-023103](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L106), [TC-023104](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L107), [TC-023105](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L108), [TC-023106](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L109), [TC-023107](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L110), [TC-023108](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L111), [TC-023109](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L112), [TC-023110](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L113), [TC-023111](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L114), [TC-023112](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L115), [TC-023113](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L116), [TC-023114](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L117), [TC-023115](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L118), [TC-023116](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L119), [TC-023117](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L120), [TC-023118](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L121), [TC-023119](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L122), [TC-023120](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L123), [TC-023121](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L124), [TC-023122](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L125), [TC-023123](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L126), [TC-023124](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L127), [TC-023125](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L128), [TC-023126](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L129), [TC-023127](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L130), [TC-023128](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L131), [TC-023129](#tc-023129), [TC-023130](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L133), [TC-023131](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L134), [TC-023132](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L135), [TC-023133](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L136), [TC-023134](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L137), [TC-023135](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L138), [TC-023136](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L139), [TC-023137](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L140), [TC-023139](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L141), [TC-023140](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L142), [TC-023141](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L143), [TC-023142](#tc-023142), [TC-023143](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L145), [TC-023144](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L146), [TC-023145](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L147), [TC-023146](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L148), [TC-023147](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L149), [TC-023148](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L150), [TC-023149](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L151), [TC-023150](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L152), [TC-023151](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L153), [TC-023152](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L154), [TC-023153](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L155), [TC-023154](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L156), [TC-023155](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L157), [TC-023156](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L158), [TC-023157](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L159), [TC-023158](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L160), [TC-023159](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L161), [TC-023160](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L162), [TC-023161](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L163), [TC-023162](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L164), [TC-023163](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L165), [TC-023164](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L166), [TC-023165](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L167), [TC-023166](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L168), [TC-023167](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L169), [TC-023168](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L170), [TC-023169](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L171), [TC-023170](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L172), [TC-023171](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L173), [TC-023172](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L174), [TC-023173](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L175), [TC-023174](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L176), [TC-023175](#tc-023175), [TC-023176](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L178), [TC-023177](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L179), [TC-023178](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L180), [TC-023179](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L181), [TC-023180](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L182), [TC-023181](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L183), [TC-023183](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L184), [TC-023184](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L185), [TC-023186](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L186), [TC-023187](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L187), [TC-023188](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L188), [TC-023189](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L189), [TC-023190](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L190), [TC-023192](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L191), [TC-023193](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L192), [TC-023194](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L193), [TC-023195](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L194), [TC-023198](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L195), [TC-023199](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L196), [TC-023200](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L197), [TC-023201](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L198), [TC-023202](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L199), [TC-023203](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L200), [TC-023204](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L201), [TC-023205](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L202), [TC-023206](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L203), [TC-023207](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L204), [TC-023208](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L205), [TC-023209](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L206), [TC-023210](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L207), [TC-023211](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L208), [TC-023212](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L209), [TC-023214](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L210), [TC-023215](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L211), [TC-023216](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L212), [TC-023219](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L213), [TC-023221](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L214), [TC-023222](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L215), [TC-023223](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L216), [TC-023224](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L217), [TC-023225](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L218), [TC-023227](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L219), [TC-023228](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L220), [TC-023229](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L221), [TC-023230](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L222), [TC-023233](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L223), [TC-023234](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L224), [TC-023235](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L225), [TC-023236](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L226), [TC-023237](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L227), [TC-023238](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L228), [TC-023239](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L229), [TC-023240](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L230), [TC-023241](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L231), [TC-023242](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L232), [TC-023243](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L233), [TC-023244](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L234), [TC-023245](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L235), [TC-023246](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L236), [TC-023247](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L237), [TC-023249](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L238), [TC-023250](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L239), [TC-023251](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L240), [TC-023254](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L241), [TC-023256](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L242), [TC-023257](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L243), [TC-023258](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L244), [TC-023259](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L245), [TC-023260](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L246), [TC-023262](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L247), [TC-023263](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L248), [TC-023264](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L249), [TC-023265](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L250) and 161 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-022994](#tc-022994) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L3)) | `needs_client_input` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-022994.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step1.purchase.json), [TD-TC-022994.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step2.reversal.json) |
| [TC-023447](#tc-023447) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L401)) | `needs_client_input` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-023447.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023447.json) |
| [TC-023129](#tc-023129) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L132)) | `requires_review` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-023129.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step1.auth-only.json), [TD-TC-023129.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step2.completion.json), [TD-TC-023129.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step3.totals.json) |
| [TC-023175](#tc-023175) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L177)) | `requires_review` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-023175.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step1.auth-only.json), [TD-TC-023175.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step2.completion.json), [TD-TC-023175.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step3.totals.json) |
| [TC-023142](#tc-023142) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L144)) | `needs_client_input` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 NYCE Debit card (transaction not supported) -> declined | [TD-TC-023142.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023142.json) |
| [TC-022992](#tc-022992) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-022992.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step1.purchase.json), [TD-TC-022992.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step2.reversal.json) |
| [TC-023008](#tc-023008) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L17)) | `requires_review` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-023008.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023008.step1.purchase.json), [TD-TC-023008.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023008.step2.totals.json) |
| [TC-023331](#tc-023331) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L304)) | `requires_review` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-023331.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step1.return.json), [TD-TC-023331.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-022994 | 1 | [TD-TC-022994.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5568384829235713` | Declared stand-in (awaiting_client_value): Account Number |
| TC-022994 | 1 | [TD-TC-022994.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `32122012155054602010` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-022994 | 1 | [TD-TC-022994.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `B385BF15034EFB9E47E52A868473DA406716` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-022994 | 2 | [TD-TC-022994.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5568384829235713` | Declared stand-in (awaiting_client_value): Account Number |
| TC-022994 | 2 | [TD-TC-022994.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3212` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-023447 | 1 | [TD-TC-023447.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023447.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `22FDA26D2C8CA5200017452F01F7970FC99B` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-023129 | 1 | [TD-TC-023129.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `5562154629473681` | Declared stand-in (awaiting_client_value): Account Number |
| TC-023129 | 1 | [TD-TC-023129.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `30032012292030289210` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-023129 | 1 | [TD-TC-023129.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `ABE553DB52027A7A211103D0812F9CD4A13C` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-023129 | 2 | [TD-TC-023129.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | `5562154629473681` | Declared stand-in (awaiting_client_value): Account Number |
| TC-023129 | 2 | [TD-TC-023129.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3003` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-023175 | 1 | [TD-TC-023175.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `5561279170799738` | Declared stand-in (awaiting_client_value): Account Number |
| TC-023175 | 1 | [TD-TC-023175.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `30042014336073850710` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-023175 | 1 | [TD-TC-023175.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `B0356F77C3D1BB8CB54D96891CA0D802AD1E` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-023175 | 2 | [TD-TC-023175.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | `5561279170799738` | Declared stand-in (awaiting_client_value): Account Number |
| TC-023175 | 2 | [TD-TC-023175.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3004` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-023142 | 1 | [TD-TC-023142.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023142.json#L14) → `Standard Message Data Segment → AccountNumber` | `5564775926412531` | Declared stand-in (awaiting_client_value): Account Number |
| TC-023142 | 1 | [TD-TC-023142.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023142.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3010` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-022992 | 1 | [TD-TC-022992.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5561745866316011` | Declared stand-in (awaiting_client_value): Account Number |
| TC-022992 | 1 | [TD-TC-022992.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `32082018711565783910` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-022992 | 1 | [TD-TC-022992.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `4069A77D6F77C9B736E17303A054B78BBC69` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-022992 | 2 | [TD-TC-022992.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5561745866316011` | Declared stand-in (awaiting_client_value): Account Number |
| TC-022992 | 2 | [TD-TC-022992.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3208` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-023008 | 1 | [TD-TC-023008.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023008.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533501001511544` | Declared stand-in (awaiting_client_value): Account Number |
| + 2 more with the same kind of finding: [TC-023008](#tc-023008), [TC-023331](#tc-023331) | | | | |

### Expected behavior

- Client to supply the value; recalculate the segment length when it is filled in.

### Why it matters

- Declared stand-in: test_data_meta/TD-TC-022994.step1.purchase.meta.json lists AccountNumber = '5568384829235713' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5568384829235713'.
- Declared stand-in: test_data_meta/TD-TC-022994.step1.purchase.meta.json lists CardDiscretionaryBlockData = '32122012155054602010' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '32122012155054602010'.
- Declared stand-in: test_data_meta/TD-TC-022994.step1.purchase.meta.json lists EncryptedPINBlockData = 'B385BF15034EFB9E47E52A868473DA406716' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'B385BF15034EFB9E47E52A868473DA406716'.
- Declared stand-in: test_data_meta/TD-TC-022994.step2.reversal.meta.json lists AccountNumber = '5568384829235713' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5568384829235713'.
- Declared stand-in: test_data_meta/TD-TC-022994.step2.reversal.meta.json lists CardDiscretionaryBlockData = '3212' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '3212'.
- Declared stand-in: test_data_meta/TD-TC-023447.meta.json lists EncryptedPINBlockData = '22FDA26D2C8CA5200017452F01F7970FC99B' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '22FDA26D2C8CA5200017452F01F7970FC99B'.
- Declared stand-in: test_data_meta/TD-TC-023129.step1.auth-only.meta.json lists AccountNumber = '5562154629473681' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5562154629473681'.
- Declared stand-in: test_data_meta/TD-TC-023129.step1.auth-only.meta.json lists CardDiscretionaryBlockData = '30032012292030289210' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '30032012292030289210'.
- Declared stand-in: test_data_meta/TD-TC-023129.step1.auth-only.meta.json lists EncryptedPINBlockData = 'ABE553DB52027A7A211103D0812F9CD4A13C' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'ABE553DB52027A7A211103D0812F9CD4A13C'.
- Declared stand-in: test_data_meta/TD-TC-023129.step2.completion.meta.json lists AccountNumber = '5562154629473681' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5562154629473681'.
- Declared stand-in: test_data_meta/TD-TC-023129.step2.completion.meta.json lists CardDiscretionaryBlockData = '3003' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '3003'.
- Declared stand-in: test_data_meta/TD-TC-023175.step1.auth-only.meta.json lists EncryptedPINBlockData = 'B0356F77C3D1BB8CB54D96891CA0D802AD1E' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'B0356F77C3D1BB8CB54D96891CA0D802AD1E'.
- Declared stand-in: test_data_meta/TD-TC-023142.meta.json lists AccountNumber = '5564775926412531' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5564775926412531'.
- Declared stand-in: test_data_meta/TD-TC-023142.meta.json lists CardDiscretionaryBlockData = '3010' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '3010'.
- Declared stand-in: test_data_meta/TD-TC-022992.step1.purchase.meta.json lists EncryptedPINBlockData = '4069A77D6F77C9B736E17303A054B78BBC69' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '4069A77D6F77C9B736E17303A054B78BBC69'.
- Declared stand-in: test_data_meta/TD-TC-023008.step1.purchase.meta.json lists EncryptedPINBlockData = '243168DFA9E239FABEBEC989B5F6D156826E' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '243168DFA9E239FABEBEC989B5F6D156826E'.
- Declared stand-in: test_data_meta/TD-TC-023331.step1.return.meta.json lists AccountNumber = '5532856337408539' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5532856337408539'.
- Declared stand-in: test_data_meta/TD-TC-023331.step1.return.meta.json lists CardDiscretionaryBlockData = '32052012287398227310' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '32052012287398227310'.
- Declared stand-in: test_data_meta/TD-TC-023331.step1.return.meta.json lists EncryptedPINBlockData = '2662D3A015FE879456C5AA12BB9796CA5D9C' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '2662D3A015FE879456C5AA12BB9796CA5D9C'.

### Acceptance criteria

- Client to supply the value; recalculate the segment length when it is filled in.

**Test data excerpt - [TC-022994](#tc-022994), step 1, `TD-TC-022994.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 14
"AccountNumber": "5568384829235713",
// expected
"AccountNumber": "5568384829235713",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
// actual - line 15
"CardDiscretionaryBlockData": "32122012155054602010",
// expected
"CardDiscretionaryBlockData": "32122012155054602010",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
// actual - line 16
"EncryptedPINBlockData": "B385BF15034EFB9E47E52A868473DA406716",
// expected
"EncryptedPINBlockData": "B385BF15034EFB9E47E52A868473DA406716",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d9"></a>

## Defect 9: Other points to confirm

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 2 shown (23 in the run) · **Defect id:** S-05 (also in 27-11 (76 test cases))

<details><summary>All 23 test cases of the run with this defect (click to expand)</summary>

[TC-023098](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L101), [TC-023116](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L119), [TC-023117](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L120), [TC-023120](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L123), [TC-023121](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L124), [TC-023122](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L125), [TC-023123](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L126), [TC-023124](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L127), [TC-023125](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L128), [TC-023126](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L129), [TC-023129](#tc-023129), [TC-023135](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L138), [TC-023161](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L163), [TC-023162](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L164), [TC-023166](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L168), [TC-023167](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L169), [TC-023168](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L170), [TC-023169](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L171), [TC-023170](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L172), [TC-023171](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L173), [TC-023172](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L174), [TC-023175](#tc-023175), [TC-023179](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L181)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-023129](#tc-023129) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L132)) | `requires_review` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-023129.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step1.auth-only.json), [TD-TC-023129.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step2.completion.json), [TD-TC-023129.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step3.totals.json) |
| [TC-023175](#tc-023175) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L177)) | `requires_review` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-023175.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step1.auth-only.json), [TD-TC-023175.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step2.completion.json), [TD-TC-023175.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-023129 | 2 | TD-TC-023129.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |
| TC-023175 | 2 | TD-TC-023175.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |

### Expected behavior

- Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130.

### Why it matters

- ATL105 says EMV data is not required on reversal transactions, but it says nothing about completions. The completion is a preauthorized Purchase/Capture (it carries the authorization's Approval Number).

### Acceptance criteria

- Confirm with BUYPASS / SME.

**Specification reference (ATL105, word for word):**

- Section 10.14.2.4 Supported Transaction Types (EMV), PDF p.161 (printed 10-82): "EMV data is not required on Reversal transactions." ([ATL105 text line 7663](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L7663))
- Element 5 Approval Number (Chapter 13), PDF p.368 (printed 13-28): "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ([ATL105 text line 21570](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21570))

<a id="d10"></a>

## Defect 10: Totals Request device versions are generated placeholders

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 4 shown (48 in the run) · **Defect id:** I-05 (also in 27-11 (74 test cases))

<details><summary>All 48 test cases of the run with this defect (click to expand)</summary>

[TC-023007](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L16), [TC-023008](#tc-023008), [TC-023025](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L33), [TC-023026](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L34), [TC-023043](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L50), [TC-023044](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L51), [TC-023060](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L66), [TC-023061](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L67), [TC-023077](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L82), [TC-023078](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L83), [TC-023094](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L98), [TC-023095](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L99), [TC-023128](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L131), [TC-023129](#tc-023129), [TC-023130](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L133), [TC-023174](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L176), [TC-023175](#tc-023175), [TC-023176](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L178), [TC-023210](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L207), [TC-023211](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L208), [TC-023212](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L209), [TC-023245](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L235), [TC-023246](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L236), [TC-023247](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L237), [TC-023280](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L263), [TC-023281](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L264), [TC-023282](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L265), [TC-023315](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L291), [TC-023316](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L292), [TC-023317](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L293), [TC-023330](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L303), [TC-023331](#tc-023331), [TC-023339](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L311), [TC-023340](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L312), [TC-023348](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L319), [TC-023349](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L320), [TC-023356](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L326), [TC-023357](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L327), [TC-023364](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L333), [TC-023365](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L334), [TC-023372](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L340), [TC-023373](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L341), [TC-023376](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L343), [TC-023380](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L346), [TC-023384](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L349), [TC-023387](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L351), [TC-023390](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L353), [TC-023393](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L355)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-023129](#tc-023129) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L132)) | `requires_review` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-023129.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step1.auth-only.json), [TD-TC-023129.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step2.completion.json), [TD-TC-023129.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step3.totals.json) |
| [TC-023175](#tc-023175) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L177)) | `requires_review` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-023175.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step1.auth-only.json), [TD-TC-023175.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step2.completion.json), [TD-TC-023175.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step3.totals.json) |
| [TC-023008](#tc-023008) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L17)) | `requires_review` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-023008.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023008.step1.purchase.json), [TD-TC-023008.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023008.step2.totals.json) |
| [TC-023331](#tc-023331) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L304)) | `requires_review` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-023331.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step1.return.json), [TD-TC-023331.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-023129 | 3 | [TD-TC-023129.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step3.totals.json#L5) → `Totals Data Segment` | `W9MPCJQC, SPMT1ZYY, EYS952XB` | The device version fields of the Totals Request are generated values |
| TC-023175 | 3 | [TD-TC-023175.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step3.totals.json#L5) → `Totals Data Segment` | `4GYEECZ2, DR95BSTG, E1JPL2BD` | The device version fields of the Totals Request are generated values |
| TC-023008 | 2 | [TD-TC-023008.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023008.step2.totals.json#L5) → `Totals Data Segment` | `CUM66LPJ, KAOIP23H, 7GJ2GDM1` | The device version fields of the Totals Request are generated values |
| TC-023331 | 2 | [TD-TC-023331.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step2.totals.json#L5) → `Totals Data Segment` | `D2YD2GZ5, BLL511VX, KLUE1C2J` | The device version fields of the Totals Request are generated values |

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

**Test data excerpt - [TC-023129](#tc-023129), step 3, `TD-TC-023129.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d11"></a>

## Defect 11: Totals: Authorization Only (AO) bucket after the flow

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 2 shown (6 in the run) · **Defect id:** S-02 (also in 27-11 (10 test cases))

<details><summary>All 6 test cases of the run with this defect (click to expand)</summary>

[TC-023129](#tc-023129), [TC-023175](#tc-023175), [TC-023211](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L208), [TC-023246](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L236), [TC-023281](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L264), [TC-023316](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L292)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-023129](#tc-023129) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L132)) | `requires_review` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-023129.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step1.auth-only.json), [TD-TC-023129.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step2.completion.json), [TD-TC-023129.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step3.totals.json) |
| [TC-023175](#tc-023175) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L177)) | `requires_review` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-023175.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step1.auth-only.json), [TD-TC-023175.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step2.completion.json), [TD-TC-023175.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-023129 | 3 | [TD-TC-023129.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step3.totals.json#L5) → `Totals Data Segment` | `DB  ` | The Authorization Only step has no AO bucket in the totals |
| TC-023175 | 3 | [TD-TC-023175.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step3.totals.json#L5) → `Totals Data Segment` | `DB  ` | The Authorization Only step has no AO bucket in the totals |

### Expected behavior

- Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.

### Why it matters

- Section 12.6 lists Preauthorization (AO) as bucket 4, and the grand total leaves the AO bucket out. This flow has an approved Authorization Only, but only the DB bucket is sent. ATL105 says cancellations subtract from the AO bucket; it does not say whether a completed authorization stays in it.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" ([ATL105 text line 3719](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3719))

**Test data excerpt - [TC-023129](#tc-023129), step 3, `TD-TC-023129.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d12"></a>

## Defect 12: Expected Response Code not stated for a step, or several codes accepted

**Priority:** Medium · **Kind:** Test case issue to correct · **Test cases:** 2 shown (146 in the run) · **Defect id:** C-04 (also in 27-11 (299 test cases))

<details><summary>All 146 test cases of the run with this defect (click to expand)</summary>

[TC-022992](#tc-022992), [TC-023000](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L9), [TC-023001](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L10), [TC-023002](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L11), [TC-023004](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L13), [TC-023005](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L14), [TC-023006](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L15), [TC-023007](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L16), [TC-023018](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L26), [TC-023019](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L27), [TC-023020](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L28), [TC-023022](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L30), [TC-023023](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L31), [TC-023024](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L32), [TC-023025](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L33), [TC-023036](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L43), [TC-023037](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L44), [TC-023038](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L45), [TC-023040](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L47), [TC-023041](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L48), [TC-023042](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L49), [TC-023043](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L50), [TC-023053](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L59), [TC-023054](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L60), [TC-023055](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L61), [TC-023057](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L63), [TC-023058](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L64), [TC-023059](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L65), [TC-023060](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L66), [TC-023070](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L75), [TC-023071](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L76), [TC-023072](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L77), [TC-023074](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L79), [TC-023075](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L80), [TC-023076](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L81), [TC-023077](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L82), [TC-023087](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L91), [TC-023088](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L92), [TC-023089](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L93), [TC-023091](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L95), [TC-023092](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L96), [TC-023093](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L97), [TC-023094](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L98), [TC-023097](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L100), [TC-023119](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L122), [TC-023121](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L124), [TC-023122](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L125), [TC-023127](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L130), [TC-023128](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L131), [TC-023143](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L145), [TC-023165](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L167), [TC-023167](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L169), [TC-023168](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L170), [TC-023173](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L175), [TC-023174](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L176), [TC-023203](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L200), [TC-023205](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L202), [TC-023206](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L203), [TC-023209](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L206), [TC-023210](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L207), [TC-023238](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L228), [TC-023240](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L230), [TC-023241](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L231), [TC-023244](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L234), [TC-023245](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L235), [TC-023273](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L256), [TC-023275](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L258), [TC-023276](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L259), [TC-023279](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L262), [TC-023280](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L263), [TC-023308](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L284), [TC-023310](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L286), [TC-023311](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L287), [TC-023314](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L290), [TC-023315](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L291), [TC-023324](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L297), [TC-023325](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L298), [TC-023326](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L299), [TC-023327](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L300), [TC-023328](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L301), [TC-023329](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L302), [TC-023330](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L303), [TC-023331](#tc-023331), [TC-023332](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L305), [TC-023334](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L306), [TC-023335](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L307), [TC-023336](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L308), [TC-023337](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L309), [TC-023338](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L310), [TC-023339](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L311), [TC-023340](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L312), [TC-023341](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L313), [TC-023343](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L314), [TC-023344](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L315), [TC-023345](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L316), [TC-023346](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L317), [TC-023347](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L318), [TC-023348](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L319), [TC-023349](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L320), [TC-023351](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L321), [TC-023352](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L322), [TC-023353](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L323), [TC-023354](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L324), [TC-023355](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L325), [TC-023356](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L326), [TC-023357](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L327), [TC-023359](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L328), [TC-023360](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L329), [TC-023361](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L330), [TC-023362](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L331), [TC-023363](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L332), [TC-023364](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L333), [TC-023365](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L334), [TC-023367](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L335), [TC-023368](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L336), [TC-023369](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L337), [TC-023370](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L338), [TC-023371](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L339), [TC-023372](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L340), [TC-023373](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L341), [TC-023375](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L342), [TC-023376](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L343), [TC-023377](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L344), [TC-023379](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L345), [TC-023380](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L346), [TC-023381](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L347), [TC-023383](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L348), [TC-023384](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L349), [TC-023386](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L350), [TC-023387](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L351), [TC-023389](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L352), [TC-023390](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L353), [TC-023392](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L354), [TC-023393](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L355), [TC-023408](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L369), [TC-023410](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L371), [TC-023412](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L373), [TC-023414](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L375), [TC-023416](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L377), [TC-023418](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L379), [TC-023433](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L388), [TC-023434](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L389), [TC-023435](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L390), [TC-023436](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L391), [TC-023437](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L392), [TC-023438](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L393)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-022992](#tc-022992) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-022992.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step1.purchase.json), [TD-TC-022992.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step2.reversal.json) |
| [TC-023331](#tc-023331) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L304)) | `requires_review` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-023331.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step1.return.json), [TD-TC-023331.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-022992 | - | test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)` | `expected_response.response_code (step 2)` = `null` | The test case accepts several Response Codes instead of one |
| TC-023331 | - | test case record [test_cases.jsonl line 304](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L304) → `step 1 expected_response` | `step 1 expected_response` = `null` | The test case does not state the expected Response Code |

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

<a id="d13"></a>

## Defect 13: Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (6 in the run) · **Defect id:** S-06 (also in 27-11 (8 test cases))

<details><summary>All 6 test cases of the run with this defect (click to expand)</summary>

[TC-023331](#tc-023331), [TC-023340](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L312), [TC-023349](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L320), [TC-023357](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L327), [TC-023365](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L334), [TC-023373](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L341)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-023331](#tc-023331) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L304)) | `requires_review` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-023331.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step1.return.json), [TD-TC-023331.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-023331 | 2 | [TD-TC-023331.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

### Why it matters

- Section 9.2: a Merchandise Return increases the count and decreases the dollar amount, so the card bucket nets to count 00001 and amount -$15.00. Card Type Total Amount (Element 15) is a fixed-length unsigned 8-digit amount and ATL105 does not say how a negative net amount is sent; the file sends 00000000.

### Acceptance criteria

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places" ([ATL105 text line 21868](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21868))

**Test data excerpt - [TC-023331](#tc-023331), step 2, `TD-TC-023331.step2.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; S-06: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
```

<a id="d14"></a>

## Defect 14: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Priority:** Low · **Kind:** Citation issue · **Test cases:** 1 shown (32 in the run) · **Defect id:** Q-03 (also in 27-11 (95 test cases))

<details><summary>All 32 test cases of the run with this defect (click to expand)</summary>

[TC-023100](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L103), [TC-023107](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L110), [TC-023108](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L111), [TC-023118](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L121), [TC-023145](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L147), [TC-023152](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L154), [TC-023153](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L155), [TC-023163](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L165), [TC-023184](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L185), [TC-023192](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L191), [TC-023202](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L199), [TC-023219](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L213), [TC-023227](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L219), [TC-023237](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L227), [TC-023254](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L241), [TC-023262](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L247), [TC-023272](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L255), [TC-023289](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L269), [TC-023297](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L275), [TC-023307](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L283), [TC-023445](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L400), [TC-023447](#tc-023447), [TC-023448](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L402), [TC-023449](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L403), [TC-023450](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L404), [TC-023452](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L406), [TC-023453](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L407), [TC-023454](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L408), [TC-023455](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L409), [TC-023458](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L410), [TC-023459](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L411), [TC-023460](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L412)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-023447](#tc-023447) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L401)) | `needs_client_input` | BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-023447.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023447.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-023447 | - | test case record [test_cases.jsonl line 401](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L401) → `spec_basis[1]` | `spec_basis[1]` = `p.363: "Account Number: ANS max 24"` | The quote cited for p.363 is not word-for-word in ATL105 |

### Expected behavior

- Quote the text exactly as it appears on the page.

### Why it matters

- The test case quotes "Account Number: ANS max 24" for p.363. Not word-for-word: all its words are on the cited page, but not in this form.

**BA explanation:** "Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule."

### Acceptance criteria

- Every spec_basis quote is ATL105 text, word for word, on the cited page and about this transaction.

<a id="not-defects"></a>

## Not defects (shown so they are not raised again)

One row per kind of finding with its first example; each test case section below lists its own.

| Kind | Finding (first example) | Test cases | Actual | Where | Why it is correct |
|---|---|---|---|---|---|
| Information | Join Account Number and expiry with '=' in the wire message | [TC-022994](#tc-022994), [TC-023129](#tc-023129), [TC-023175](#tc-023175), [TC-023142](#tc-023142), [TC-022992](#tc-022992) | `5568384829235713 / 3212` | [TD-TC-022994.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step2.reversal.json#L14), [TD-TC-022994.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5568384829235713=3212. No change in the test data. |
| Intended violation of a negative test (correct) | Step 2: same sequence number as the original - check failed | [TC-022994](#tc-022994) | `000002` | [TD-TC-022994.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `229941`). |
| Intended violation of a negative test (correct) | Account Number is not valid | [TC-023447](#tc-023447) | `AAAAAAAAAAAAAAAAAAAAAAAAA` | [TD-TC-023447.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023447.json#L14) → `Standard Message Data Segment → AccountNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).`). |
| Intended violation of a negative test (correct) | Approval Number is empty | [TC-023142](#tc-023142) | `(empty)` | [TD-TC-023142.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023142.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Approval Number.`). |
| Intended violation of a negative test (correct) | Segment 100 is missing | [TC-023451](#tc-023451) | `(absent)` | TD-TC-023451.json | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Add Segment 100.`). |

<a id="test-data"></a>

## Test data - actual and expected, per test case

For each test case: its findings (actual value, where it is, what it should be), the test data as delivered (click to expand) and the expected test data - the same file with every change; each changed line ends with a `//` comment naming the defect id. Values in `<...>` must come from the client, BUYPASS or the previous response.

<a id="tc-022994"></a>

### TC-022994 (BR26_TS1_TC5) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8011` (Purchase reversal), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 3](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L3) · **Every field against ATL105:** [Result_MD_Folder/TC-022994.md](Result_MD_Folder/TC-022994.md) · **Step-by-step guide:** [TC-022994-Manual-Validation.md](Manual%20Validation/TC-022994-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-022994.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8011` | [TD-TC-022994.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '011' = see Appendix E. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-022994.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=946CDE98F83D6682, 9F36=1776, 9F37=F3D47D5C, 95=8000008000` | [TD-TC-022994.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-022994.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step1.purchase.json#L9), [TD-TC-022994.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5568384829235713` | [TD-TC-022994.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `32122012155054602010` | [TD-TC-022994.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `B385BF15034EFB9E47E52A868473DA406716` | [TD-TC-022994.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5568384829235713` | [TD-TC-022994.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3212` | [TD-TC-022994.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-022994.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `229941`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5568384829235713 / 3212` | [TD-TC-022994.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step2.reversal.json#L14), [TD-TC-022994.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5568384829235713=3212. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-022994.step1.purchase.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "5568384829235713",
      "CardDiscretionaryBlockData": "32122012155054602010",
      "EncryptedPINBlockData": "B385BF15034EFB9E47E52A868473DA406716",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "229941",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601239C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608946CDE98F83D66829F2701809F3303E0F0C89F34035E03029F3501229F360217769F3704F3D47D5C9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-022994.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",  // I-01: recalculate: 111 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "5568384829235713",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "32122012155054602010",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "B385BF15034EFB9E47E52A868473DA406716",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "229941",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601239C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608946CDE98F83D66829F2701809F3303E0F0C89F34035E03029F3501229F360217769F3704F3D47D5C9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-022994.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5568384829235713",
      "CardDiscretionaryBlockData": "3212",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "002YII",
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
          "VariableInformation": "051"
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

<details open><summary>Test data - expected, step 2: TD-TC-022994.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5568384829235713",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3212",  // INFO: the wire message sends AccountNumber '=' this value: 5568384829235713=3212; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('229941') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "002YII",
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
          "VariableInformation": "051"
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

<a id="tc-023447"></a>

### TC-023447 (BR26_TS20_TC1) - Account Number one byte over its documented maximum length (24)

**Test name:** BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined. **What the test does:** step 1 sends `E011` (Balance Inquiry), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 401](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L401) · **Every field against ATL105:** [Result_MD_Folder/TC-023447.md](Result_MD_Folder/TC-023447.md) · **Step-by-step guide:** [TC-023447-Manual-Validation.md](Manual%20Validation/TC-023447-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `E011` | [TD-TC-023447.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023447.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'E' = Balance Inquiry; Card Type '011' = see Appendix E. |
| D-09 | The card data is empty (Card Discretionary Block Data) | Test data defect | `(empty)` | [TD-TC-023447.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023447.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field. |
| Q-03 | The quote cited for p.363 is not word-for-word in ATL105 | Citation issue | `spec_basis[1]` = `p.363: "Account Number: ANS max 24"` | test case record [test_cases.jsonl line 401](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L401) → `spec_basis[1]` | Quote the text exactly as it appears on the page. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-023447.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023447.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=721E33C3C845FC89, 9F36=6F39, 9F37=9694D928, 95=8000008000` | [TD-TC-023447.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023447.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-04 | Contactless chip data reuses the contact tag set | Awaiting client input / run-time value | `22 tags, CVM 9F34 = 5E0302` | [TD-TC-023447.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023447.json#L54) → `EMV Request Data Segment → EMVChipData` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-023447.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023447.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `22FDA26D2C8CA5200017452F01F7970FC99B` | [TD-TC-023447.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023447.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Account Number is not valid | Intended violation of a negative test (correct) | `AAAAAAAAAAAAAAAAAAAAAAAAA` | [TD-TC-023447.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023447.json#L14) → `Standard Message Data Segment → AccountNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).`). |

<details><summary>Test data - actual, step 1: TD-TC-023447.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "109",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "E",
        "CardType": "011"
      },
      "AccountNumber": "AAAAAAAAAAAAAAAAAAAAAAAAA",
      "CardDiscretionaryBlockData": "",
      "EncryptedPINBlockData": "22FDA26D2C8CA5200017452F01F7970FC99B",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "234471",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "071"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601019C01319F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608721E33C3C845FC899F2701809F3303E0F0C89F34035E03029F3501229F36026F399F37049694D9289F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-023447.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "109",  // I-01: recalculate: 096 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type 'E' = Balance Inquiry; Card Type '011' = see Appendix E.
        "TransactionType": "E",
        "CardType": "011"
      },
      "AccountNumber": "AAAAAAAAAAAAAAAAAAAAAAAAA",  // N-01: different from step None ('A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).') on purpose - the rule this negative test breaks; keep
      "CardDiscretionaryBlockData": "",  // D-09: Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card pr
      "EncryptedPINBlockData": "22FDA26D2C8CA5200017452F01F7970FC99B",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "234471",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "071"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601019C01319F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608721E33C3C845FC899F2701809F3303E0F0C89F34035E03029F3501229F36026F399F37049694D9289F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-023129"></a>

### TC-023129 (BR26_TS7_TC34) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3011` (POS Authorization Only), expected Response Code `2`; step 2 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 132](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L132) · **Every field against ATL105:** [Result_MD_Folder/TC-023129.md](Result_MD_Folder/TC-023129.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `3011` | [TD-TC-023129.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '011' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-023129.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `DB  ` | [TD-TC-023129.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-023129.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-023129.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=8011CB9A7E646373, 9F36=8258, 9F37=CA78F168, 95=8000008000` | [TD-TC-023129.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `W9MPCJQC, SPMT1ZYY, EYS952XB` | [TD-TC-023129.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-023129.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step1.auth-only.json#L9), [TD-TC-023129.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5562154629473681` | [TD-TC-023129.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `30032012292030289210` | [TD-TC-023129.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `ABE553DB52027A7A211103D0812F9CD4A13C` | [TD-TC-023129.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5562154629473681` | [TD-TC-023129.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3003` | [TD-TC-023129.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-023129.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `DB  ` | [TD-TC-023129.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5562154629473681 / 3003` | [TD-TC-023129.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step2.completion.json#L14), [TD-TC-023129.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5562154629473681=3003. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-023129.step1.auth-only.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "011"
      },
      "AccountNumber": "5562154629473681",
      "CardDiscretionaryBlockData": "30032012292030289210",
      "EncryptedPINBlockData": "ABE553DB52027A7A211103D0812F9CD4A13C",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "231291",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601049C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26088011CB9A7E6463739F2701809F3303E0F0C89F34035E03029F3501229F360282589F3704CA78F1689F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-023129.step1.auth-only.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",  // I-01: recalculate: 111 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '011' = see Appendix E.
        "TransactionType": "3",
        "CardType": "011"
      },
      "AccountNumber": "5562154629473681",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "30032012292030289210",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "ABE553DB52027A7A211103D0812F9CD4A13C",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "231291",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601049C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26088011CB9A7E6463739F2701809F3303E0F0C89F34035E03029F3501229F360282589F3704CA78F1689F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-023129.step2.completion.json (click to expand)</summary>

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
      "AccountNumber": "5562154629473681",
      "CardDiscretionaryBlockData": "3003",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "231291",
      "ApprovalNumber": "VBK4DJ",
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
          "VariableInformation": "051"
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

<details open><summary>Test data - expected, step 2: TD-TC-023129.step2.completion.json (changed lines end with //)</summary>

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
      "AccountNumber": "5562154629473681",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3003",  // INFO: the wire message sends AccountNumber '=' this value: 5562154629473681=3003; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "231291",
      "ApprovalNumber": "VBK4DJ",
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
          "VariableInformation": "051"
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

<details><summary>Test data - actual, step 3: TD-TC-023129.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "W9MPCJQC",
      "SoftwareVersion": "SPMT1ZYY",
      "FirmwareVersion": "EYS952XB",
      "SequenceNumber": "231292",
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

<details open><summary>Test data - expected, step 3: TD-TC-023129.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "W9MPCJQC",
      "SoftwareVersion": "SPMT1ZYY",
      "FirmwareVersion": "EYS952XB",
      "SequenceNumber": "231292",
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

<a id="tc-023175"></a>

### TC-023175 (BR26_TS8_TC32) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3011` (POS Authorization Only), expected Response Code `2`; step 2 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 177](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L177) · **Every field against ATL105:** [Result_MD_Folder/TC-023175.md](Result_MD_Folder/TC-023175.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `3011` | [TD-TC-023175.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '011' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-023175.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `DB  ` | [TD-TC-023175.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-023175.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-023175.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=4BFB1454239399FF, 9F36=6A86, 9F37=4B1E0A4D, 95=8000008000` | [TD-TC-023175.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-04 | Contactless chip data reuses the contact tag set | Awaiting client input / run-time value | `22 tags, CVM 9F34 = 5E0302` | [TD-TC-023175.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `4GYEECZ2, DR95BSTG, E1JPL2BD` | [TD-TC-023175.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-023175.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step1.auth-only.json#L9), [TD-TC-023175.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5561279170799738` | [TD-TC-023175.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `30042014336073850710` | [TD-TC-023175.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `B0356F77C3D1BB8CB54D96891CA0D802AD1E` | [TD-TC-023175.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5561279170799738` | [TD-TC-023175.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3004` | [TD-TC-023175.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-023175.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `DB  ` | [TD-TC-023175.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5561279170799738 / 3004` | [TD-TC-023175.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step2.completion.json#L14), [TD-TC-023175.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5561279170799738=3004. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-023175.step1.auth-only.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "011"
      },
      "AccountNumber": "5561279170799738",
      "CardDiscretionaryBlockData": "30042014336073850710",
      "EncryptedPINBlockData": "B0356F77C3D1BB8CB54D96891CA0D802AD1E",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "231751",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "071"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601239C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26084BFB1454239399FF9F2701809F3303E0F0C89F34035E03029F3501229F36026A869F37044B1E0A4D9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-023175.step1.auth-only.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",  // I-01: recalculate: 111 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '011' = see Appendix E.
        "TransactionType": "3",
        "CardType": "011"
      },
      "AccountNumber": "5561279170799738",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "30042014336073850710",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "B0356F77C3D1BB8CB54D96891CA0D802AD1E",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "231751",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "071"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601239C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26084BFB1454239399FF9F2701809F3303E0F0C89F34035E03029F3501229F36026A869F37044B1E0A4D9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-023175.step2.completion.json (click to expand)</summary>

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
      "AccountNumber": "5561279170799738",
      "CardDiscretionaryBlockData": "3004",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "231751",
      "ApprovalNumber": "AHC4LI",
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
          "VariableInformation": "071"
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

<details open><summary>Test data - expected, step 2: TD-TC-023175.step2.completion.json (changed lines end with //)</summary>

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
      "AccountNumber": "5561279170799738",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3004",  // INFO: the wire message sends AccountNumber '=' this value: 5561279170799738=3004; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "231751",
      "ApprovalNumber": "AHC4LI",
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
          "VariableInformation": "071"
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

<details><summary>Test data - actual, step 3: TD-TC-023175.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "4GYEECZ2",
      "SoftwareVersion": "DR95BSTG",
      "FirmwareVersion": "E1JPL2BD",
      "SequenceNumber": "231752",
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

<details open><summary>Test data - expected, step 3: TD-TC-023175.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "4GYEECZ2",
      "SoftwareVersion": "DR95BSTG",
      "FirmwareVersion": "E1JPL2BD",
      "SequenceNumber": "231752",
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

<a id="tc-023142"></a>

### TC-023142 (BR26_TS7_TC46) - Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 NYCE Debit card (transaction not supported) -> declined

**Test name:** BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm). **What the test does:** step 1 sends `C011` (Mail/Phone Reversal), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 144](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L144) · **Every field against ATL105:** [Result_MD_Folder/TC-023142.md](Result_MD_Folder/TC-023142.md) · **Step-by-step guide:** [TC-023142-Manual-Validation.md](Manual%20Validation/TC-023142-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `C011` | [TD-TC-023142.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023142.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '011' = see Appendix E. |
| C-02 | The rule this negative test claims to break is not in ATL105 | Test case defect | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 NYCE Debit card (transaction not supported) -> declined`; expected Response Code `1` | test case record [test_cases.jsonl line 144](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L144) → `test_objective` | Remove or rewrite the test around a rule ATL105 states. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-023142.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023142.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5564775926412531` | [TD-TC-023142.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023142.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3010` | [TD-TC-023142.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023142.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Approval Number is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-023142.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023142.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Approval Number.`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5564775926412531 / 3010` | [TD-TC-023142.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023142.json#L14), [TD-TC-023142.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023142.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5564775926412531=3010. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-023142.json (click to expand)</summary>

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
      "AccountNumber": "5564775926412531",
      "CardDiscretionaryBlockData": "3010",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "231421",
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
          "VariableInformation": "051"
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

<details open><summary>Test data - expected, step 1: TD-TC-023142.json (changed lines end with //)</summary>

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
      "AccountNumber": "5564775926412531",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3010",  // INFO: the wire message sends AccountNumber '=' this value: 5564775926412531=3010; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "231421",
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
          "VariableInformation": "051"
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

<a id="tc-022992"></a>

### TC-022992 (BR26_TS1_TC3) - Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier

**Test name:** BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved. **What the test does:** step 1 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8011` (Purchase reversal), expected Response Code 0/2.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L1) · **Every field against ATL105:** [Result_MD_Folder/TC-022992.md](Result_MD_Folder/TC-022992.md) · **Step-by-step guide:** [TC-022992-Manual-Validation.md](Manual%20Validation/TC-022992-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-022992.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `8011` | [TD-TC-022992.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '011' = see Appendix E. |
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 2)` = `null` | test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-022992.step1.purchase.json line 56](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step1.purchase.json#L56) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=EFDB5D8C1C32BAE1, 9F36=90D2, 9F37=1388982E, 95=8000008000` | [TD-TC-022992.step1.purchase.json line 59](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step1.purchase.json#L59) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-022992.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step1.purchase.json#L9), [TD-TC-022992.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5561745866316011` | [TD-TC-022992.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `32082018711565783910` | [TD-TC-022992.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `4069A77D6F77C9B736E17303A054B78BBC69` | [TD-TC-022992.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5561745866316011` | [TD-TC-022992.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3208` | [TD-TC-022992.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5561745866316011 / 3208` | [TD-TC-022992.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step2.reversal.json#L14), [TD-TC-022992.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5561745866316011=3208. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-022992.step1.purchase.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "5561745866316011",
      "CardDiscretionaryBlockData": "32082018711565783910",
      "EncryptedPINBlockData": "4069A77D6F77C9B736E17303A054B78BBC69",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "229921",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "049",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        },
        {
          "VariableInformationIndicator": "028",
          "VariableInformationLength": "001",
          "VariableInformation": "Y"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601129C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608EFDB5D8C1C32BAE19F2701809F3303E0F0C89F34035E03029F3501229F360290D29F37041388982E9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-022992.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",  // I-01: recalculate: 111 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "5561745866316011",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "32082018711565783910",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "4069A77D6F77C9B736E17303A054B78BBC69",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "229921",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "049",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        },
        {
          "VariableInformationIndicator": "028",
          "VariableInformationLength": "001",
          "VariableInformation": "Y"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601129C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608EFDB5D8C1C32BAE19F2701809F3303E0F0C89F34035E03029F3501229F360290D29F37041388982E9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-022992.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5561745866316011",
      "CardDiscretionaryBlockData": "3208",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "229921",
      "ApprovalNumber": "1Z7VC2",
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
          "VariableInformation": "051"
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

<details open><summary>Test data - expected, step 2: TD-TC-022992.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5561745866316011",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3208",  // INFO: the wire message sends AccountNumber '=' this value: 5561745866316011=3208; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "229921",
      "ApprovalNumber": "1Z7VC2",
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
          "VariableInformation": "051"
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

<a id="tc-023008"></a>

### TC-023008 (BR26_TS1_TC19) - Running total / state: Purchase/Capture approved -> Totals Request

**Test name:** BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 17](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L17) · **Every field against ATL105:** [Result_MD_Folder/TC-023008.md](Result_MD_Folder/TC-023008.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-023008.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023008.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `DB  ` | [TD-TC-023008.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023008.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-023008.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023008.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=E06B2EE065D41DB4, 9F36=4772, 9F37=0DE18368, 95=8000008000` | [TD-TC-023008.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023008.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `CUM66LPJ, KAOIP23H, 7GJ2GDM1` | [TD-TC-023008.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023008.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-023008.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023008.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533501001511544` | [TD-TC-023008.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023008.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `31042018556782228110` | [TD-TC-023008.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023008.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `243168DFA9E239FABEBEC989B5F6D156826E` | [TD-TC-023008.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023008.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-023008.step1.purchase.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "5533501001511544",
      "CardDiscretionaryBlockData": "31042018556782228110",
      "EncryptedPINBlockData": "243168DFA9E239FABEBEC989B5F6D156826E",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "230081",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601289C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608E06B2EE065D41DB49F2701809F3303E0F0C89F34035E03029F3501229F360247729F37040DE183689F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-023008.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",  // I-01: recalculate: 111 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "5533501001511544",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "31042018556782228110",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "243168DFA9E239FABEBEC989B5F6D156826E",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "230081",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601289C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608E06B2EE065D41DB49F2701809F3303E0F0C89F34035E03029F3501229F360247729F37040DE183689F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-023008.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "CUM66LPJ",
      "SoftwareVersion": "KAOIP23H",
      "FirmwareVersion": "7GJ2GDM1",
      "SequenceNumber": "230082",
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

<details open><summary>Test data - expected, step 2: TD-TC-023008.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "CUM66LPJ",
      "SoftwareVersion": "KAOIP23H",
      "FirmwareVersion": "7GJ2GDM1",
      "SequenceNumber": "230082",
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

<a id="tc-023451"></a>

### TC-023451 (BR26_TS2_TC1) - required segment 100 Standard Message Data Segment omitted

**Test name:** BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined. **What the test does:** step 1 sends `` (?), expected Response Code `1`.

**Status:** `ready` · **AI result:** REVIEW - Yes, after the points to confirm are answered · **Test case record:** [test_cases.jsonl line 405](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L405) · **Every field against ATL105:** [Result_MD_Folder/TC-023451.md](Result_MD_Folder/TC-023451.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| C-07 | The 'different terminal' is a generated value not set up at BUYPASS | To confirm with BUYPASS / SME | `None` | [TD-TC-023451.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023451.json) → `Standard Message Data Segment → TerminalIdentifier` | Use a second real terminal of the same merchant. |
| N-01 | Segment 100 is missing | Intended violation of a negative test (correct) | `(absent)` | TD-TC-023451.json | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Add Segment 100.`). |

<details><summary>Test data - actual, step 1: TD-TC-023451.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "071"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601229C01009F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26081A4B87B9FC916F4B9F2701809F3303E0F0C89F34035E03029F3501229F3602A3219F370483BE07499F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-023451.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "071"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601229C01009F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26081A4B87B9FC916F4B9F2701809F3303E0F0C89F34035E03029F3501229F3602A3219F370483BE07499F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-023331"></a>

### TC-023331 (BR26_TS13_TC9) - Running total / state: Merchandise Return approved -> Totals Request

**Test name:** BUYPASS ATL105 NYCE Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `7011` (Merchandise return), expected Response Code 0/2; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 304](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L304) · **Every field against ATL105:** [Result_MD_Folder/TC-023331.md](Result_MD_Folder/TC-023331.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `7011` | [TD-TC-023331.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '7' = Merchandise return; Card Type '011' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `DB  ` | [TD-TC-023331.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 1 expected_response` = `null` | test case record [test_cases.jsonl line 304](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L304) → `step 1 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-023331.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=4CC44AB7108B064F, 9F36=E8CE, 9F37=89A58400, 95=8000008000` | [TD-TC-023331.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `D2YD2GZ5, BLL511VX, KLUE1C2J` | [TD-TC-023331.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-023331.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532856337408539` | [TD-TC-023331.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `32052012287398227310` | [TD-TC-023331.step1.return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step1.return.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `2662D3A015FE879456C5AA12BB9796CA5D9C` | [TD-TC-023331.step1.return.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step1.return.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-06 | The totals do not match the transactions of the flow | To confirm with BUYPASS / SME | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-023331.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step2.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS how a negative net amount is reported in the Totals Request. |

<details><summary>Test data - actual, step 1: TD-TC-023331.step1.return.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "011"
      },
      "AccountNumber": "5532856337408539",
      "CardDiscretionaryBlockData": "32052012287398227310",
      "EncryptedPINBlockData": "2662D3A015FE879456C5AA12BB9796CA5D9C",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "233311",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601079C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26084CC44AB7108B064F9F2701809F3303E0F0C89F34035E03029F3501229F3602E8CE9F370489A584009F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-023331.step1.return.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "124",  // I-01: recalculate: 111 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '7' = Merchandise return; Card Type '011' = see Appendix E.
        "TransactionType": "7",
        "CardType": "011"
      },
      "AccountNumber": "5532856337408539",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "32052012287398227310",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "2662D3A015FE879456C5AA12BB9796CA5D9C",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "233311",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601079C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26084CC44AB7108B064F9F2701809F3303E0F0C89F34035E03029F3501229F3602E8CE9F370489A584009F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-023331.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "D2YD2GZ5",
      "SoftwareVersion": "BLL511VX",
      "FirmwareVersion": "KLUE1C2J",
      "SequenceNumber": "233312",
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

<details open><summary>Test data - expected, step 2: TD-TC-023331.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "D2YD2GZ5",
      "SoftwareVersion": "BLL511VX",
      "FirmwareVersion": "KLUE1C2J",
      "SequenceNumber": "233312",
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

1. **Other negative tests that break a second rule besides the one under test** - open [TC-022994](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L3) and read the test name and objective, then open [TD-TC-022994.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode`: actual `0011`; expected: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.
2. **Totals Request does not match the transactions of the flow** - open [TC-023129](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L132) and read the test name and objective, then open [TD-TC-023129.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step3.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Count 00001, amount 00001500, grand total 00001500
3. **Negative tests whose premise is not in ATL105 - the expected decline is not justified** - open [TC-023142](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L144) and read the test name and objective, then open test case record [test_cases.jsonl line 144](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L144) → `test_objective`: actual `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 NYCE Debit card (transaction not supported) -> declined`; expected Response Code `1`; expected: Remove or rewrite the test around a rule ATL105 states.
4. **The Terminal Identifier is a generated placeholder, yet the test cases are marked ready** - open [TC-022994](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L3) and read the test name and objective, then open [TD-TC-022994.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step1.purchase.json#L9), [TD-TC-022994.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821001`; expected: Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
5. **Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)** - open [TC-023129](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L132) and read the test name and objective, then open [TD-TC-023129.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode`: actual `3011`; expected: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '011' = see Appendix E.
6. **'Different terminal' negative tests use a terminal BUYPASS does not know** - open [TC-023451](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L405) and read the test name and objective, then open [TD-TC-023451.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023451.json) → `Standard Message Data Segment → TerminalIdentifier`: actual `None`; expected: Use a second real terminal of the same merchant.
7. **EMV chip data is generated, not captured from a card or simulator** - open [TC-022994](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L3) and read the test name and objective, then open [TD-TC-022994.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum`: actual `2012091700000100000102171`; expected: Confirm the checksum of the host's current CA Public Key file before execution.
8. **Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)** - open [TC-022994](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L3) and read the test name and objective, then open [TD-TC-022994.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber`: actual `5568384829235713`; expected: Client to supply the value; recalculate the segment length when it is filled in.
9. **Other points to confirm** - open [TC-023129](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L132) and read the test name and objective, then open TD-TC-023129.step2.completion.json: actual `(absent)`; expected: Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130.
10. **Totals Request device versions are generated placeholders** - open [TC-023129](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L132) and read the test name and objective, then open [TD-TC-023129.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step3.totals.json#L5) → `Totals Data Segment`: actual `W9MPCJQC, SPMT1ZYY, EYS952XB`; expected: Use the versions of the certified device that runs the test.
11. **Totals: Authorization Only (AO) bucket after the flow** - open [TC-023129](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L132) and read the test name and objective, then open [TD-TC-023129.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step3.totals.json#L5) → `Totals Data Segment`: actual `DB  `; expected: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
12. **Expected Response Code not stated for a step, or several codes accepted** - open [TC-022992](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L1) and read the test name and objective, then open test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)`: actual `expected_response.response_code (step 2)` = `null`; expected: State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
13. **Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts** - open [TC-023331](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L304) and read the test name and objective, then open [TD-TC-023331.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step2.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
14. **ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context** - open [TC-023447](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L401) and read the test name and objective, then open test case record [test_cases.jsonl line 401](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl#L401) → `spec_basis[1]`: actual `spec_basis[1]` = `p.363: "Account Number: ANS max 24"`; expected: Quote the text exactly as it appears on the page.

## Summary for BA

**14 defects in 9 of the 9 test cases; 5 of them are high priority.**

Raised in the BA defect log:

- Negative tests whose premise is not in ATL105 - the expected decline is not justified - 1 test case(s) (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11)).

Also found by the validator (high priority):

- Other negative tests that break a second rule besides the one under test - 3 test case(s) (also in 27-11 (3 test cases)).
- Totals Request does not match the transactions of the flow - 2 test case(s) (also in 27-11 (28 test cases)).
- The Terminal Identifier is a generated placeholder, yet the test cases are marked ready - 8 test case(s) (also in 27-11 (838 test cases)).
- Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) - 5 test case(s) (also in 27-11 (11 test cases)).

Medium and low priority: 'Different terminal' negative tests use a terminal BUYPASS does not know (1); EMV chip data is generated, not captured from a card or simulator (7); Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (8); Other points to confirm (2); Totals Request device versions are generated placeholders (4); Totals: Authorization Only (AO) bucket after the flow (2); Expected Response Code not stated for a step, or several codes accepted (2); Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (1); ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (1).

The risk is misleading test results and coverage, not a demonstrated host defect: the requests must match the scenario each test claims, and nothing can run before the real client values are supplied.

## ATL105 v2026-5 compendium grounding

The validator quotes the ATL105 specification text of release 2026-4 (above). Every defect kind of this sheet is also linked to the rules of the BUYPASS ATL105 v2026-5 Reference Compendium (847 rules, recorded in `knowledge_base/atl105_knowledge.db`). **Basis** = the compendium rule states the requirement the defect checks; **related** = rules to read with the finding; **outside the compendium** = the requirement is in a chapter the compendium does not cover, so the 2026-4 text quoted above is the only basis. Each rule id below was checked against the knowledge base when this sheet was written.

| Defect id | Defect | Test cases in the run | Compendium basis (v2026-5) | Related rules | Outside the compendium |
|---|---|---:|---|---|---|
| D-09 | A negative test breaks more than the one rule it is meant to break | 115 | - | VARINFO-RULE-044, ELEM-A-RULE-112, CODE-RULE-033, ELEM-A-RULE-016 | - |
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | 18 | CODE-RULE-052, CODE-RULE-053, SEG-RULE-058, SEG-RULE-059 | SEG-RULE-057 | - |
| C-02 | Negative test premise contradicts ATL105 (the rule it claims to break does not exist) | 1 | - | SEG-RULE-061, SEG-RULE-043 | - |
| I-01 | Terminal Identifier is a generated placeholder | 409 | - | ELEM-A-RULE-111, ELEM-A-RULE-112, SEG-RULE-008 | - |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | 296 | - | SEG-RULE-007, SEG-RULE-012, VARINFO-RULE-013, VARINFO-RULE-044, VARINFO-RULE-098, VARINFO-RULE-059, SEG-RULE-116 | - |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | 33 | - | ELEM-A-RULE-112, CODE-RULE-033, VARINFO-RULE-084 | - |
| I-04 | EMV chip data is generated, not from a card / simulator | 167 | - | SEG-RULE-116, ELEM-B-RULE-083 | - |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | 146 | - | ELEM-A-RULE-090, ELEM-A-RULE-091, ELEM-A-RULE-092 | - |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | 411 | - | SEG-RULE-073, SEG-RULE-002 | - |
| I-05 | Totals Request device versions are generated placeholders | 48 | - | SEG-RULE-055, SEG-RULE-056 | - |
| S-05 | Other points to confirm | 23 | - | - | - |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | 6 | - | CODE-RULE-053, SEG-RULE-058 | - |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | 6 | - | CODE-RULE-052 | - |
| Q-03 | Quote is not word-for-word | 31 | - | - | - |
| Q-04 | Citation or device checkpoint from an unrelated section or document | 1 | - | - | - |

Basis rules, word for word from the compendium:

- **CODE-RULE-052** (compendium p.292; spec p9-8): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8"
- **CODE-RULE-053** (compendium p.292; spec p9-8): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8"
- **SEG-RULE-058** (compendium p.39; spec p12-20): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)"
- **SEG-RULE-059** (compendium p.39; spec p12-20): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)"

### v2026-5 rule changes that touch this run

Segments sent by the run's requests: 100 (665), 105 (48), 111 (666), 130 (168). Appendix I tables sent in Segment 111: 003 (8), 005 (666), 006 (6), 007 (6), 009 (6), 012 (6), 014 (6), 018 (6), 028 (4), 029 (4), 030 (169), 031 (666), 032 (1), 040 (6), 041 (6), 042 (6), 055 (6), 060 (6), 082 (6).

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
Run key `nyce_debit:main:20261130-171355-743b39` - 18 result(s) recorded by the AI / SME review between 2026-11-30T18:10 and 2026-11-30T18:24: COMPLIANT 5 · NEEDS_SME 5 · REJECTED 5 · CONFIRMED 3. Every rule id and quote was checked against the ATL105 v2026-5 compendium when it was recorded (`add-finding` refuses anything else); corrected results are replaced by their correction.

| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | Rationale | By |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `600b2eb0` | **COMPLIANT** | TC-022992 | NONE | Segment 111 -> Table 082 | `Table 082 (absent)` | Table 082 on Incremental Authorization transaction types | CODE-RULE-063 | high | Worklist main A1: Opened TD-TC-022992.step1.purchase.json, TD-TC-022992.step2.reversal.json and its sidecar. The test case is a Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier (BR26_TS1_TC3), not an Incremental Authorization s | copilot |
| 2 | `1d2dea18` | **COMPLIANT** | TC-022992 | NONE | Segments 102/111 -> non-fuel product measurement | `No Segment 102 or Table 078` | Apply when non-fuel product data is carried | ELEM-B-RULE-140 | high | Worklist main A2: Opened TD-TC-022992.step1.purchase.json, TD-TC-022992.step2.reversal.json and its sidecar. The request has no product-code segment or Table 078; compliance is limited to the absence of this conditional payload - no fleet product payload was validated. | copilot |
| 3 | `5fc7e866` | **COMPLIANT** | TC-022999 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 4256` | Table 082 with a 4-character Terminal Transaction Number | VARINFO-RULE-195 | high | Worklist main A3: Opened TD-TC-022999.json and its sidecar. The 'Decision table: Purchase/Capture with incremental = original' (BR26_TS1_TC10) request sends Table 082 with length 004 (4256, an awaited client value). The mandate is for Discover only; the NYCE Debit request carries the table in the do | copilot |
| 4 | `2e329bb7` | **NEEDS_SME** | TC-022999 | NONE | Segment 111 -> Table 082 | `4256; awaiting_client_value` | Unique TTN per open original IA; retained across its series | VARINFO-RULE-196 | medium | Worklist main A4: Opened TD-TC-022999.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. | copilot |
| 5 | `aab21572` | **COMPLIANT** | TC-022999 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 4256` | Table 082 may be sent; the optionality statement covers Visa / MasterCard / Amex | VARINFO-RULE-197 | high | Worklist main A5: Opened TD-TC-022999.json and its sidecar. The rule makes Table 082 optional for Visa, MasterCard and Amex; the NYCE Debit request sends it anyway, so its presence cannot break the rule. | copilot |
| 6 | `1415c676` | **COMPLIANT** | TC-023143 | NONE | Segment 111 -> Table 032 | `08001I` | Do not send or interpret sub-table 11 as a refund authorization indicator | VARINFO-RULE-167 | high | Worklist main A6: Opened TD-TC-023143.json and its sidecar; Table 032 carries sub-table(s) 08, not the reserved sub-table 11. | copilot |
| 7 | `1ad1c10c` | **REJECTED** | TC-022994 | D-09 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0011 (card type 011)` | An Appendix E-2b financial card type of the debit card family (011 is listed as '011 Debit checking Debit'); not 020 Credit | - | high | Worklist main C1: Opened TD-TC-022994.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a NYCE Debit test and Appendix E-2b lists 011 as a financial Prompt Code card type of the debit card family; the 'not 020' finding is a framework false positive for t | copilot |
| 8 | `032a2b7a` | **CONFIRMED** | TC-023129 | D-01 (TOTALS_FLOW_MISMATCH) | Step 3 Segment 105 -> totals | `DB count 00001, amount 00000000, grand total 00000000` | count 00001, amount 00001500, grand total 00001500 for this flow | CODE-RULE-052 | high | Worklist main C2: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, bu | copilot |
| 9 | `d73751f7` | **REJECTED** | TC-023142 | C-02 (X_NEG_PREMISE) | Test objective (negative premise) | `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 NYCE Debit card (transaction not supported) -> declined` | Keep the negative test: Mail/Phone Reversal is not a supported debit card transaction | - | high | Worklist main C3: Opened TD-TC-023142.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of NYCE Debit: the debit card list of supported transactions does not include Mail/Phone Reversal, so the negative premise is grounded. | copilot |
| 10 | `511b6b5c` | **REJECTED** | TC-022992 | D-11 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0011 (card type 011)` | An Appendix E-2b financial card type of the debit card family (011 is listed as '011 Debit checking Debit'); not 020 Credit | - | high | Worklist main C4: Opened TD-TC-022992.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a NYCE Debit test and Appendix E-2b lists 011 as a financial Prompt Code card type of the debit card family; the 'not 020' finding is a framework false positive for t | copilot |
| 11 | `7c0cb073` | **REJECTED** | TC-023451 | C-07 (X_NEG_RANDOM_TERMINAL) | Segment 100 -> TerminalIdentifier | `Segment 100 omitted; no TerminalIdentifier` | Do not infer a different generated terminal from an omitted segment | - | high | Worklist main C5: Opened TD-TC-023451.json. The negative objective (required segment 100 Standard Message Data Segment omitted) omits Segment 100; the finding's empty value comes from that design, not from an unregistered terminal. The recorded C-07 filter also treats the generated terminal as an en | copilot |
| 12 | `31cbe82f` | **NEEDS_SME** | TC-022992 | C-04 (EXPECTED_RESPONSE_OPEN) | Expected Response Code | `any of 0, 2` | An operation-specific Response Code oracle | - | medium | Worklist main C6: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-022992.step1.purchase. | copilot |
| 13 | `35f58be9` | **NEEDS_SME** | TC-023129 | S-05 (EMV_COMPLETION_NO_CHIP_DATA) | Step 2 -> Segment 130 | `(absent)` | BUYPASS-confirmed chip-data requirements for this EMV completion | - | medium | Worklist main C7: Opened the original EMV request, the completion and their sidecars. The completion carries no chip-data segment; the worklist supplies no compendium basis that decides this completion-specific requirement. Files opened: TD-TC-023129.step1.auth-only.json, TD-TC-023129.step2.completi | copilot |
| 14 | `6e536c40` | **NEEDS_SME** | TC-023129 | S-02 (TOTALS_AO_BUCKET) | Segment 105 -> AO bucket | `DB  ` | Clarify the AO bucket treatment after the flow | CODE-RULE-053 | medium | Worklist main C8: Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-023129.step1.aut | copilot |
| 15 | `e48ea832` | **NEEDS_SME** | TC-023331 | S-06 (TOTALS_NEGATIVE_NET) | Segment 105 -> totals | `count 00001, amount 00000000, grand total 00000000` | BUYPASS-confirmed encoding of a negative amount after the return | CODE-RULE-052 | medium | Worklist main C9: Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-023331.step1.return.json, TD-TC-023331.step2.totals.json. | copilot |
| 16 | `3ae355fd` | **CONFIRMED** | TC-022992 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5561745866316011` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E1: Opened TD-TC-022992.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not  | copilot |
| 17 | `76e6703c` | **CONFIRMED** | TC-022994 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5568384829235713` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E2: Opened TD-TC-022994.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not  | copilot |
| 18 | `50a3f000` | **REJECTED** | TC-023008 | D-11 (FIELD_105_13) | Step 2 Segment 105 -> CardLabel | `'DB'` | 'DB' (Section 9.2 category of this flow), as sent | - | high | Additional review of easy-read card P6 (FIELD_105_13, not in the worklist): opened TD-TC-023008.step1.purchase.json, TD-TC-023008.step2.totals.json. The totals request (line 20) uses the 'DB' category and debit card transactions, which Section 9.2 groups under 'DB'. The validator expects the CC buck | copilot |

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
- **CODE-RULE-053** (compendium p.292; spec p9-8) [result 14]: "Grand total excludes AO, SV1, SV3, SV4, HD"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 15]: "Merchandise Return +count/−amount"
- **ATL105 2026-3, PDF p.69** [result 18]: "DB Debit"
<!-- ATL105-KB:AI-REVIEW:END -->

<a id="appendix"></a>

## Appendix - run files checked, documents and how this sheet was produced

The run's `MANIFEST.json` lists 1,500 files with their SHA-256; 1,500 of them are in the folder. Files these test cases use:

| File | SHA-256 | Same as MANIFEST.json |
|---|---|---|
| [test_cases/test_cases.jsonl](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_cases/test_cases.jsonl) | `da5221d3d2dce714…` | yes |
| [test_data/TD-TC-022994.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step1.purchase.json) | `69ce1443fa7379c6…` | yes |
| [test_data/TD-TC-022994.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022994.step2.reversal.json) | `82e426cc12112839…` | yes |
| [test_data/TD-TC-023447.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023447.json) | `9224a604a1bc666f…` | yes |
| [test_data/TD-TC-023129.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step1.auth-only.json) | `9ba5c891e50e7a95…` | yes |
| [test_data/TD-TC-023129.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step2.completion.json) | `5fa2bec199942c5f…` | yes |
| [test_data/TD-TC-023129.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023129.step3.totals.json) | `793b0aafae977da6…` | yes |
| [test_data/TD-TC-023175.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step1.auth-only.json) | `cb2b97ceda711fb2…` | yes |
| [test_data/TD-TC-023175.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step2.completion.json) | `4f98b5076b472c34…` | yes |
| [test_data/TD-TC-023175.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023175.step3.totals.json) | `00a50b903cc6794b…` | yes |
| [test_data/TD-TC-023142.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023142.json) | `cf12c30346eed75d…` | yes |
| [test_data/TD-TC-022992.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step1.purchase.json) | `42c99aca0e99c2b3…` | yes |
| [test_data/TD-TC-022992.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-022992.step2.reversal.json) | `6ef911e8a33ecb50…` | yes |
| [test_data/TD-TC-023008.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023008.step1.purchase.json) | `0d0a6a1bef5fa78c…` | yes |
| [test_data/TD-TC-023008.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023008.step2.totals.json) | `7a2c1658ee703518…` | yes |
| [test_data/TD-TC-023451.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023451.json) | `6cec81670ed18011…` | yes |
| [test_data/TD-TC-023331.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step1.return.json) | `b3b574998f23c669…` | yes |
| [test_data/TD-TC-023331.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/nyce_debit/test_data/TD-TC-023331.step2.totals.json) | `58edcce659c42f3e…` | yes |

The other 697 test data files of the run were read as well, for the checks across test cases (Sequence Number per terminal, identical requests).

| Document | What it is |
|---|---|
| [Result_MD_Folder/ATL105-TD-Validation-Summary.md](Result_MD_Folder/ATL105-TD-Validation-Summary.md) | Summary: every finding with the ATL105 section, PDF page, printed page and exact text, how to check it by hand and the fix |
| [Result_MD_Folder/TC-022994.md](Result_MD_Folder/TC-022994.md) | BR26_TS1_TC5: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-023447.md](Result_MD_Folder/TC-023447.md) | BR26_TS20_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-023129.md](Result_MD_Folder/TC-023129.md) | BR26_TS7_TC34: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-023175.md](Result_MD_Folder/TC-023175.md) | BR26_TS8_TC32: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-023142.md](Result_MD_Folder/TC-023142.md) | BR26_TS7_TC46: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-022992.md](Result_MD_Folder/TC-022992.md) | BR26_TS1_TC3: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-023008.md](Result_MD_Folder/TC-023008.md) | BR26_TS1_TC19: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-023451.md](Result_MD_Folder/TC-023451.md) | BR26_TS2_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-023331.md](Result_MD_Folder/TC-023331.md) | BR26_TS13_TC9: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Manual Validation/TC-022994-Manual-Validation.md](Manual%20Validation/TC-022994-Manual-Validation.md) | BR26_TS1_TC5: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-023447-Manual-Validation.md](Manual%20Validation/TC-023447-Manual-Validation.md) | BR26_TS20_TC1: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-023142-Manual-Validation.md](Manual%20Validation/TC-023142-Manual-Validation.md) | BR26_TS7_TC46: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-022992-Manual-Validation.md](Manual%20Validation/TC-022992-Manual-Validation.md) | BR26_TS1_TC3: step-by-step manual validation guide with the ATL105 extracts |

Produced with (from `core-auth-ai-validation-framework/regression-artifact-validator`): `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\nyce_debit --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\nyce_debit" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc`. The validator ran on all 412 test cases of the run; this sheet covers the test cases above.

