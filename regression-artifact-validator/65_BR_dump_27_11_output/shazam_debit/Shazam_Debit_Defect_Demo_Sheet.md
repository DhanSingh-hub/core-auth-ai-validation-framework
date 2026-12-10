# Shazam Debit run 65BR-27-11: defect demo sheet for the BA review

> <!-- ATL105-KB:EASY-READ --> **Easier to read:** [Shazam_Debit_Defect_Sheet_Easy_Read.md](Shazam_Debit_Defect_Sheet_Easy_Read.md) lists only the defects, each with one example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 2026-3 PDF page to check it by hand. This sheet keeps the full technical detail.

## Purpose and scope

This sheet validates the AI-generated run `shazam_debit` (main run, 412 test cases) with the ATL105 validator and the ATL105 v2026-5 knowledge base. It shows what changed since the previous recorded run, every defect the validator finds with all affected test cases, and the actual and expected test data of representative test cases. Every finding was produced by the ATL105 validator from the test case definitions and their test data files, every ATL105 text quoted here was found word for word on its PDF page, and every compendium rule cited was checked against the knowledge base.

| Item | Value |
|---|---|
| Run | [shazam_debit](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/) - MasterCard Credit run of 27 Nov 2026, build `atl105-full-generated-f6271caa31` (only this run was used; its files were checked against the run's own MANIFEST.json - see the appendix) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf` |
| Test cases | [TC-038137](#tc-038137), [TC-038590](#tc-038590), [TC-038272](#tc-038272), [TC-038318](#tc-038318), [TC-038285](#tc-038285), [TC-038135](#tc-038135), [TC-038151](#tc-038151), [TC-038594](#tc-038594), [TC-038474](#tc-038474) |
| AI result | FAIL 8 · REVIEW 1 |
| Readiness | 4 `needs_client_input`, 4 `requires_review`, 1 `ready` |

- **TC** = test case: what the test says it will exercise (`test_cases.jsonl`, one test case per line).
- **TD** = test data: the request prepared for transmission to the host (`test_data/TD-TC-....json`).
- **DS** = data segment (Segment 100, 111, ...); **on the wire** = actually included in the transmitted request.
- **Element** = ATL105 data element (Chapter 13); **Table** = Variable Information table in Segment 111 (Appendix I).
- **FAIL** = must be fixed; **BLOCKED** = cannot run until a client or run-time value is supplied; **REVIEW** = to correct or to confirm with BUYPASS.

These are composition defects in the delivered test cases and test data, found by reading them against ATL105 - not observed production failures. No host transactions were executed for this review.

## What changed since the 27-11 run

The same validator (same ATL105 rules) was run on the 27-11 run (`mastercard_Credit_27_11_24`, 839 test cases, 1,440 test data files: FAIL 34 · BLOCKED 804 · REVIEW 1) and on this run (412 test cases, 714 test data files: FAIL 411 · REVIEW 1), so the counts below can be compared. Both runs are recorded in the ATL105 knowledge base (run keys `mastercard_Credit_27_11_24:main:20261127-171107-62a3bc` and `shazam_debit:main:20261130-171346-9df99d`). A regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.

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

[TC-038137](#tc-038137), [TC-038138](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L4), [TC-038139](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L5), [TC-038140](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L6), [TC-038141](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L7), [TC-038145](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L11), [TC-038146](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L12), [TC-038155](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L20), [TC-038156](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L21), [TC-038157](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L22), [TC-038158](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L23), [TC-038159](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L24), [TC-038163](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L28), [TC-038164](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L29), [TC-038173](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L37), [TC-038174](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L38), [TC-038175](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L39), [TC-038176](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L40), [TC-038177](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L41), [TC-038181](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L45), [TC-038182](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L46), [TC-038190](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L53), [TC-038191](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L54), [TC-038192](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L55), [TC-038193](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L56), [TC-038194](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L57), [TC-038198](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L61), [TC-038199](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L62), [TC-038207](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L69), [TC-038208](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L70), [TC-038209](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L71), [TC-038210](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L72), [TC-038211](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L73), [TC-038215](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L77), [TC-038216](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L78), [TC-038224](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L85), [TC-038225](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L86), [TC-038226](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L87), [TC-038227](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L88), [TC-038228](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L89), [TC-038232](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L93), [TC-038233](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L94), [TC-038257](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L117), [TC-038258](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L118), [TC-038259](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L119), [TC-038260](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L120), [TC-038270](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L130), [TC-038278](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L138), [TC-038285](#tc-038285), [TC-038302](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L161), [TC-038303](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L162), [TC-038304](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L163), [TC-038305](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L164), [TC-038316](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L175), [TC-038322](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L181), [TC-038341](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L195), [TC-038342](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L196), [TC-038343](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L197), [TC-038344](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L198), [TC-038352](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L206), [TC-038357](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L210), [TC-038376](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L223), [TC-038377](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L224), [TC-038378](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L225), [TC-038379](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L226), [TC-038387](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L234), [TC-038392](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L238), [TC-038411](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L251), [TC-038412](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L252), [TC-038413](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L253), [TC-038414](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L254), [TC-038422](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L262), [TC-038427](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L266), [TC-038446](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L279), [TC-038447](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L280), [TC-038448](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L281), [TC-038449](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L282), [TC-038457](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L290), [TC-038462](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L294), [TC-038469](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L299), [TC-038470](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L300), [TC-038472](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L302), [TC-038478](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L307), [TC-038479](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L308), [TC-038481](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L310), [TC-038487](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L315), [TC-038488](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L316), [TC-038490](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L318), [TC-038495](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L322), [TC-038496](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L323), [TC-038498](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L325), [TC-038503](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L329), [TC-038504](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L330), [TC-038506](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L332), [TC-038511](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L336), [TC-038512](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L337), [TC-038514](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L339), [TC-038551](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L369), [TC-038553](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L371), [TC-038555](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L373), [TC-038557](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L375), [TC-038559](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L377), [TC-038561](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L379), [TC-038588](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L400), [TC-038590](#tc-038590), [TC-038591](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L402), [TC-038592](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L403), [TC-038593](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L404), [TC-038595](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L406), [TC-038596](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L407), [TC-038597](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L408), [TC-038598](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L409), [TC-038601](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L410), [TC-038602](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L411), [TC-038603](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L412)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-038137](#tc-038137) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L3)) | `needs_client_input` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-038137.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step1.purchase.json), [TD-TC-038137.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step2.reversal.json) |
| [TC-038590](#tc-038590) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L401)) | `needs_client_input` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-038590.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038590.json) |
| [TC-038285](#tc-038285) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L144)) | `needs_client_input` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Shazam Debit card (transaction not supported) -> declined | [TD-TC-038285.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038285.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-038137 | 1 | [TD-TC-038137.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-038137 | 2 | [TD-TC-038137.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8011` | Prompt Code is not valid |
| TC-038590 | 1 | [TD-TC-038590.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038590.json#L10) → `Standard Message Data Segment → PromptCode` | `E011` | Prompt Code is not valid |
| TC-038590 | 1 | [TD-TC-038590.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038590.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `(empty)` | The card data is empty (Card Discretionary Block Data) |
| TC-038285 | 1 | [TD-TC-038285.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038285.json#L10) → `Standard Message Data Segment → PromptCode` | `C011` | Prompt Code is not valid |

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

**Test data excerpt - [TC-038137](#tc-038137), step 1, `TD-TC-038137.step1.purchase.json` (selected fields, actual then expected):**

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

[TC-038272](#tc-038272), [TC-038273](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L133), [TC-038318](#tc-038318), [TC-038319](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L178), [TC-038354](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L208), [TC-038355](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L209), [TC-038389](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L236), [TC-038390](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L237), [TC-038424](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L264), [TC-038425](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L265), [TC-038459](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L292), [TC-038460](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L293), [TC-038473](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L303), [TC-038482](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L311), [TC-038491](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L319), [TC-038499](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L326), [TC-038507](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L333), [TC-038515](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L340)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-038272](#tc-038272) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L132)) | `requires_review` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-038272.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step1.auth-only.json), [TD-TC-038272.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step2.completion.json), [TD-TC-038272.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step3.totals.json) |
| [TC-038318](#tc-038318) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L177)) | `requires_review` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-038318.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step1.auth-only.json), [TD-TC-038318.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step2.completion.json), [TD-TC-038318.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-038272 | 3 | [TD-TC-038272.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-038318 | 3 | [TD-TC-038318.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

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

**Test data excerpt - [TC-038272](#tc-038272), step 3, `TD-TC-038272.step3.totals.json` (selected fields, actual then expected):**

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

[TC-038285](#tc-038285)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-038285](#tc-038285) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L144)) | `needs_client_input` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Shazam Debit card (transaction not supported) -> declined | [TD-TC-038285.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038285.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-038285 | - | test case record [test_cases.jsonl line 144](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L144) → `test_objective` | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Shazam Debit card (transaction not supported) -> declined`; expected Response Code `1` | The rule this negative test claims to break is not in ATL105 |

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

**Test data excerpt - [TC-038285](#tc-038285), step 1, `TD-TC-038285.json` (selected fields, actual then expected):**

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

[TC-038135](#tc-038135), [TC-038136](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L2), [TC-038137](#tc-038137), [TC-038138](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L4), [TC-038139](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L5), [TC-038140](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L6), [TC-038141](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L7), [TC-038142](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L8), [TC-038143](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L9), [TC-038144](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L10), [TC-038145](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L11), [TC-038146](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L12), [TC-038147](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L13), [TC-038148](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L14), [TC-038149](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L15), [TC-038150](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L16), [TC-038151](#tc-038151), [TC-038152](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L18), [TC-038154](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L19), [TC-038155](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L20), [TC-038156](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L21), [TC-038157](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L22), [TC-038158](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L23), [TC-038159](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L24), [TC-038160](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L25), [TC-038161](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L26), [TC-038162](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L27), [TC-038163](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L28), [TC-038164](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L29), [TC-038165](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L30), [TC-038166](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L31), [TC-038167](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L32), [TC-038168](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L33), [TC-038169](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L34), [TC-038170](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L35), [TC-038172](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L36), [TC-038173](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L37), [TC-038174](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L38), [TC-038175](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L39), [TC-038176](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L40), [TC-038177](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L41), [TC-038178](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L42), [TC-038179](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L43), [TC-038180](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L44), [TC-038181](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L45), [TC-038182](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L46), [TC-038183](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L47), [TC-038184](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L48), [TC-038185](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L49), [TC-038186](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L50), [TC-038187](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L51), [TC-038189](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L52), [TC-038190](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L53), [TC-038191](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L54), [TC-038192](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L55), [TC-038193](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L56), [TC-038194](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L57), [TC-038195](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L58), [TC-038196](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L59), [TC-038197](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L60), [TC-038198](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L61), [TC-038199](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L62), [TC-038200](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L63), [TC-038201](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L64), [TC-038202](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L65), [TC-038203](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L66), [TC-038204](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L67), [TC-038206](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L68), [TC-038207](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L69), [TC-038208](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L70), [TC-038209](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L71), [TC-038210](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L72), [TC-038211](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L73), [TC-038212](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L74), [TC-038213](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L75), [TC-038214](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L76), [TC-038215](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L77), [TC-038216](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L78), [TC-038217](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L79), [TC-038218](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L80), [TC-038219](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L81), [TC-038220](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L82), [TC-038221](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L83), [TC-038223](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L84), [TC-038224](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L85), [TC-038225](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L86), [TC-038226](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L87), [TC-038227](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L88), [TC-038228](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L89), [TC-038229](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L90), [TC-038230](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L91), [TC-038231](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L92), [TC-038232](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L93), [TC-038233](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L94), [TC-038234](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L95), [TC-038235](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L96), [TC-038236](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L97), [TC-038237](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L98), [TC-038238](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L99), [TC-038240](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L100), [TC-038241](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L101), [TC-038242](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L102), [TC-038243](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L103), [TC-038244](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L104), [TC-038245](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L105), [TC-038246](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L106), [TC-038247](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L107), [TC-038248](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L108), [TC-038249](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L109), [TC-038250](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L110), [TC-038251](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L111), [TC-038252](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L112), [TC-038253](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L113), [TC-038254](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L114), [TC-038255](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L115), [TC-038256](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L116), [TC-038257](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L117), [TC-038258](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L118), [TC-038259](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L119), [TC-038260](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L120), [TC-038261](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L121), [TC-038262](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L122), [TC-038263](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L123), [TC-038264](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L124), [TC-038265](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L125), [TC-038266](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L126), [TC-038267](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L127), [TC-038268](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L128), [TC-038269](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L129), [TC-038270](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L130), [TC-038271](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L131), [TC-038272](#tc-038272), [TC-038273](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L133), [TC-038274](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L134), [TC-038275](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L135), [TC-038276](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L136), [TC-038277](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L137), [TC-038278](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L138), [TC-038279](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L139), [TC-038280](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L140), [TC-038282](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L141), [TC-038283](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L142), [TC-038284](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L143), [TC-038285](#tc-038285), [TC-038286](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L145), [TC-038287](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L146), [TC-038288](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L147), [TC-038289](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L148), [TC-038290](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L149), [TC-038291](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L150), [TC-038292](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L151), [TC-038293](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L152), [TC-038294](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L153), [TC-038295](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L154), [TC-038296](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L155), [TC-038297](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L156), [TC-038298](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L157), [TC-038299](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L158), [TC-038300](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L159), [TC-038301](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L160), [TC-038302](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L161), [TC-038303](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L162), [TC-038304](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L163), [TC-038305](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L164), [TC-038306](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L165), [TC-038307](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L166), [TC-038308](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L167), [TC-038309](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L168), [TC-038310](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L169), [TC-038311](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L170), [TC-038312](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L171), [TC-038313](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L172), [TC-038314](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L173), [TC-038315](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L174), [TC-038316](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L175), [TC-038317](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L176), [TC-038318](#tc-038318), [TC-038319](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L178), [TC-038320](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L179), [TC-038321](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L180), [TC-038322](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L181), [TC-038323](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L182), [TC-038324](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L183), [TC-038326](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L184), [TC-038327](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L185), [TC-038329](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L186), [TC-038330](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L187), [TC-038331](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L188), [TC-038332](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L189), [TC-038333](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L190), [TC-038335](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L191), [TC-038336](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L192), [TC-038337](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L193), [TC-038338](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L194), [TC-038341](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L195), [TC-038342](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L196), [TC-038343](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L197), [TC-038344](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L198), [TC-038345](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L199), [TC-038346](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L200), [TC-038347](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L201), [TC-038348](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L202), [TC-038349](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L203), [TC-038350](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L204), [TC-038351](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L205), [TC-038352](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L206), [TC-038353](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L207), [TC-038354](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L208), [TC-038355](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L209), [TC-038357](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L210), [TC-038358](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L211), [TC-038359](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L212), [TC-038362](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L213), [TC-038364](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L214), [TC-038365](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L215), [TC-038366](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L216), [TC-038367](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L217), [TC-038368](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L218), [TC-038370](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L219), [TC-038371](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L220), [TC-038372](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L221), [TC-038373](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L222), [TC-038376](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L223), [TC-038377](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L224), [TC-038378](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L225), [TC-038379](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L226), [TC-038380](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L227), [TC-038381](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L228), [TC-038382](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L229), [TC-038383](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L230), [TC-038384](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L231), [TC-038385](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L232), [TC-038386](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L233), [TC-038387](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L234), [TC-038388](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L235), [TC-038389](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L236), [TC-038390](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L237), [TC-038392](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L238), [TC-038393](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L239), [TC-038394](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L240), [TC-038397](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L241), [TC-038399](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L242), [TC-038400](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L243), [TC-038401](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L244), [TC-038402](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L245), [TC-038403](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L246), [TC-038405](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L247), [TC-038406](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L248), [TC-038407](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L249), [TC-038408](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L250) and 159 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-038137](#tc-038137) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L3)) | `needs_client_input` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-038137.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step1.purchase.json), [TD-TC-038137.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step2.reversal.json) |
| [TC-038590](#tc-038590) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L401)) | `needs_client_input` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-038590.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038590.json) |
| [TC-038272](#tc-038272) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L132)) | `requires_review` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-038272.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step1.auth-only.json), [TD-TC-038272.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step2.completion.json), [TD-TC-038272.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step3.totals.json) |
| [TC-038318](#tc-038318) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L177)) | `requires_review` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-038318.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step1.auth-only.json), [TD-TC-038318.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step2.completion.json), [TD-TC-038318.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step3.totals.json) |
| [TC-038285](#tc-038285) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L144)) | `needs_client_input` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Shazam Debit card (transaction not supported) -> declined | [TD-TC-038285.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038285.json) |
| [TC-038135](#tc-038135) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-038135.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step1.purchase.json), [TD-TC-038135.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step2.reversal.json) |
| [TC-038151](#tc-038151) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L17)) | `requires_review` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-038151.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038151.step1.purchase.json), [TD-TC-038151.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038151.step2.totals.json) |
| [TC-038474](#tc-038474) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L304)) | `requires_review` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-038474.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step1.return.json), [TD-TC-038474.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-038137 | - | [TD-TC-038137.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step1.purchase.json#L9), [TD-TC-038137.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-038590 | - | [TD-TC-038590.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038590.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-038272 | - | [TD-TC-038272.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step1.auth-only.json#L9), [TD-TC-038272.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-038318 | - | [TD-TC-038318.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step1.auth-only.json#L9), [TD-TC-038318.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-038285 | - | [TD-TC-038285.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038285.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-038135 | - | [TD-TC-038135.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step1.purchase.json#L9), [TD-TC-038135.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-038151 | - | [TD-TC-038151.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038151.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-038474 | - | [TD-TC-038474.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |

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

**Test data excerpt - [TC-038137](#tc-038137), step 1, `TD-TC-038137.step1.purchase.json` (selected fields, actual then expected):**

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

[TC-038135](#tc-038135), [TC-038136](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L2), [TC-038142](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L8), [TC-038143](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L9), [TC-038144](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L10), [TC-038147](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L13), [TC-038148](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L14), [TC-038149](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L15), [TC-038150](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L16), [TC-038151](#tc-038151), [TC-038152](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L18), [TC-038154](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L19), [TC-038160](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L25), [TC-038161](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L26), [TC-038162](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L27), [TC-038165](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L30), [TC-038166](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L31), [TC-038167](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L32), [TC-038168](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L33), [TC-038169](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L34), [TC-038170](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L35), [TC-038172](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L36), [TC-038178](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L42), [TC-038179](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L43), [TC-038180](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L44), [TC-038183](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L47), [TC-038184](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L48), [TC-038185](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L49), [TC-038186](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L50), [TC-038187](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L51), [TC-038189](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L52), [TC-038195](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L58), [TC-038196](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L59), [TC-038197](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L60), [TC-038200](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L63), [TC-038201](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L64), [TC-038202](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L65), [TC-038203](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L66), [TC-038204](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L67), [TC-038206](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L68), [TC-038212](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L74), [TC-038213](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L75), [TC-038214](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L76), [TC-038217](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L79), [TC-038218](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L80), [TC-038219](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L81), [TC-038220](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L82), [TC-038221](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L83), [TC-038223](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L84), [TC-038229](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L90), [TC-038230](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L91), [TC-038231](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L92), [TC-038234](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L95), [TC-038235](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L96), [TC-038236](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L97), [TC-038237](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L98), [TC-038238](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L99), [TC-038240](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L100), [TC-038241](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L101), [TC-038242](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L102), [TC-038243](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L103), [TC-038244](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L104), [TC-038245](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L105), [TC-038246](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L106), [TC-038247](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L107), [TC-038248](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L108), [TC-038249](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L109), [TC-038250](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L110), [TC-038251](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L111), [TC-038252](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L112), [TC-038253](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L113), [TC-038254](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L114), [TC-038255](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L115), [TC-038256](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L116), [TC-038261](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L121), [TC-038262](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L122), [TC-038263](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L123), [TC-038264](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L124), [TC-038265](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L125), [TC-038266](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L126), [TC-038267](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L127), [TC-038268](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L128), [TC-038269](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L129), [TC-038271](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L131), [TC-038272](#tc-038272), [TC-038273](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L133), [TC-038274](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L134), [TC-038275](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L135), [TC-038276](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L136), [TC-038277](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L137), [TC-038279](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L139), [TC-038280](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L140), [TC-038282](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L141), [TC-038283](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L142), [TC-038284](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L143), [TC-038286](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L145), [TC-038287](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L146), [TC-038288](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L147), [TC-038289](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L148), [TC-038290](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L149), [TC-038291](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L150), [TC-038292](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L151), [TC-038293](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L152), [TC-038294](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L153), [TC-038295](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L154), [TC-038296](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L155), [TC-038297](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L156), [TC-038298](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L157), [TC-038299](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L158), [TC-038300](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L159), [TC-038301](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L160), [TC-038306](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L165), [TC-038307](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L166), [TC-038308](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L167), [TC-038309](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L168), [TC-038310](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L169), [TC-038311](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L170), [TC-038312](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L171), [TC-038313](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L172), [TC-038314](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L173), [TC-038315](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L174), [TC-038317](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L176), [TC-038318](#tc-038318), [TC-038319](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L178), [TC-038320](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L179), [TC-038321](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L180), [TC-038323](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L182), [TC-038324](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L183), [TC-038326](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L184), [TC-038327](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L185), [TC-038329](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L186), [TC-038330](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L187), [TC-038331](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L188), [TC-038332](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L189), [TC-038333](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L190), [TC-038335](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L191), [TC-038336](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L192), [TC-038337](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L193), [TC-038338](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L194), [TC-038345](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L199), [TC-038346](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L200), [TC-038347](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L201), [TC-038348](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L202), [TC-038349](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L203), [TC-038350](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L204), [TC-038351](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L205), [TC-038353](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L207), [TC-038354](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L208), [TC-038355](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L209), [TC-038358](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L211), [TC-038359](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L212), [TC-038362](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L213), [TC-038364](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L214), [TC-038365](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L215), [TC-038366](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L216), [TC-038367](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L217), [TC-038368](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L218), [TC-038370](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L219), [TC-038371](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L220), [TC-038372](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L221), [TC-038373](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L222), [TC-038380](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L227), [TC-038381](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L228), [TC-038382](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L229), [TC-038383](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L230), [TC-038384](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L231), [TC-038385](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L232), [TC-038386](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L233), [TC-038388](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L235), [TC-038389](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L236), [TC-038390](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L237), [TC-038393](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L239), [TC-038394](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L240), [TC-038397](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L241), [TC-038399](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L242), [TC-038400](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L243), [TC-038401](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L244), [TC-038402](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L245), [TC-038403](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L246), [TC-038405](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L247), [TC-038406](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L248), [TC-038407](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L249), [TC-038408](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L250), [TC-038415](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L255), [TC-038416](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L256), [TC-038417](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L257), [TC-038418](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L258), [TC-038419](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L259), [TC-038420](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L260), [TC-038421](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L261), [TC-038423](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L263), [TC-038424](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L264), [TC-038425](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L265), [TC-038428](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L267), [TC-038429](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L268), [TC-038432](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L269), [TC-038434](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L270), [TC-038435](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L271), [TC-038436](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L272), [TC-038437](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L273), [TC-038438](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L274), [TC-038440](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L275), [TC-038441](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L276), [TC-038442](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L277), [TC-038443](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L278), [TC-038450](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L283), [TC-038451](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L284), [TC-038452](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L285), [TC-038453](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L286), [TC-038454](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L287), [TC-038455](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L288), [TC-038456](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L289), [TC-038458](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L291), [TC-038459](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L292), [TC-038460](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L293), [TC-038463](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L295), [TC-038464](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L296), [TC-038467](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L297), [TC-038468](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L298), [TC-038471](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L301), [TC-038473](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L303), [TC-038474](#tc-038474), [TC-038475](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L305), [TC-038477](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L306), [TC-038480](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L309), [TC-038482](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L311), [TC-038483](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L312), [TC-038484](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L313), [TC-038486](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L314), [TC-038489](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L317), [TC-038491](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L319), [TC-038492](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L320), [TC-038494](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L321), [TC-038497](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L324), [TC-038499](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L326), [TC-038500](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L327), [TC-038502](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L328), [TC-038505](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L331), [TC-038507](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L333), [TC-038508](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L334), [TC-038510](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L335), [TC-038513](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L338), [TC-038515](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L340), [TC-038516](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L341), [TC-038518](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L342), [TC-038519](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L343), [TC-038520](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L344), [TC-038522](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L345), [TC-038523](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L346), [TC-038524](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L347) and 46 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-038272](#tc-038272) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L132)) | `requires_review` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-038272.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step1.auth-only.json), [TD-TC-038272.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step2.completion.json), [TD-TC-038272.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step3.totals.json) |
| [TC-038318](#tc-038318) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L177)) | `requires_review` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-038318.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step1.auth-only.json), [TD-TC-038318.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step2.completion.json), [TD-TC-038318.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step3.totals.json) |
| [TC-038135](#tc-038135) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-038135.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step1.purchase.json), [TD-TC-038135.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step2.reversal.json) |
| [TC-038151](#tc-038151) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L17)) | `requires_review` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-038151.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038151.step1.purchase.json), [TD-TC-038151.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038151.step2.totals.json) |
| [TC-038474](#tc-038474) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L304)) | `requires_review` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-038474.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step1.return.json), [TD-TC-038474.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-038272 | 1 | [TD-TC-038272.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3011` | Prompt Code is not valid |
| TC-038272 | 2 | [TD-TC-038272.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-038272 | 3 | [TD-TC-038272.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | `DB  ` | Card Label (Totals) is not valid |
| TC-038318 | 1 | [TD-TC-038318.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3011` | Prompt Code is not valid |
| TC-038318 | 2 | [TD-TC-038318.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-038318 | 3 | [TD-TC-038318.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | `DB  ` | Card Label (Totals) is not valid |
| TC-038135 | 1 | [TD-TC-038135.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-038135 | 2 | [TD-TC-038135.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8011` | Prompt Code is not valid |
| TC-038151 | 1 | [TD-TC-038151.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038151.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-038151 | 2 | [TD-TC-038151.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038151.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `DB  ` | Card Label (Totals) is not valid |
| TC-038474 | 1 | [TD-TC-038474.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | `7011` | Prompt Code is not valid |
| TC-038474 | 2 | [TD-TC-038474.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `DB  ` | Card Label (Totals) is not valid |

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

**Test data excerpt - [TC-038272](#tc-038272), step 1, `TD-TC-038272.step1.auth-only.json` (selected fields, actual then expected):**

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

[TC-038138](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L4), [TC-038141](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L7), [TC-038156](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L21), [TC-038159](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L24), [TC-038174](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L38), [TC-038177](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L41), [TC-038191](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L54), [TC-038194](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L57), [TC-038208](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L70), [TC-038211](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L73), [TC-038225](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L86), [TC-038228](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L89), [TC-038258](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L118), [TC-038260](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L120), [TC-038303](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L162), [TC-038305](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L164), [TC-038342](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L196), [TC-038344](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L198), [TC-038377](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L224), [TC-038379](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L226), [TC-038412](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L252), [TC-038414](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L254), [TC-038447](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L280), [TC-038449](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L282), [TC-038470](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L300), [TC-038479](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L308), [TC-038488](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L316), [TC-038496](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L323), [TC-038504](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L330), [TC-038512](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L337), [TC-038594](#tc-038594), [TC-038595](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L406), [TC-038596](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L407)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-038594](#tc-038594) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L405)) | `ready` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined | required segment 100 Standard Message Data Segment omitted | [TD-TC-038594.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038594.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-038594 | 1 | [TD-TC-038594.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038594.json) → `Standard Message Data Segment → TerminalIdentifier` | `None` | The 'different terminal' is a generated value not set up at BUYPASS |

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

[TC-038135](#tc-038135), [TC-038136](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L2), [TC-038137](#tc-038137), [TC-038138](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L4), [TC-038139](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L5), [TC-038140](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L6), [TC-038141](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L7), [TC-038142](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L8), [TC-038143](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L9), [TC-038144](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L10), [TC-038145](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L11), [TC-038146](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L12), [TC-038147](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L13), [TC-038148](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L14), [TC-038149](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L15), [TC-038150](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L16), [TC-038151](#tc-038151), [TC-038152](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L18), [TC-038154](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L19), [TC-038155](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L20), [TC-038156](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L21), [TC-038157](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L22), [TC-038158](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L23), [TC-038159](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L24), [TC-038160](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L25), [TC-038161](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L26), [TC-038162](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L27), [TC-038163](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L28), [TC-038164](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L29), [TC-038165](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L30), [TC-038166](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L31), [TC-038167](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L32), [TC-038168](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L33), [TC-038169](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L34), [TC-038170](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L35), [TC-038240](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L100), [TC-038241](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L101), [TC-038242](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L102), [TC-038243](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L103), [TC-038244](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L104), [TC-038245](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L105), [TC-038246](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L106), [TC-038247](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L107), [TC-038248](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L108), [TC-038249](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L109), [TC-038250](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L110), [TC-038251](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L111), [TC-038252](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L112), [TC-038253](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L113), [TC-038254](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L114), [TC-038255](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L115), [TC-038256](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L116), [TC-038257](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L117), [TC-038258](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L118), [TC-038259](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L119), [TC-038260](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L120), [TC-038261](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L121), [TC-038262](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L122), [TC-038263](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L123), [TC-038264](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L124), [TC-038265](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L125), [TC-038266](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L126), [TC-038267](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L127), [TC-038268](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L128), [TC-038269](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L129), [TC-038270](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L130), [TC-038271](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L131), [TC-038272](#tc-038272), [TC-038273](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L133), [TC-038274](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L134), [TC-038275](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L135), [TC-038276](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L136), [TC-038277](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L137), [TC-038278](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L138), [TC-038279](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L139), [TC-038280](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L140), [TC-038282](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L141), [TC-038283](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L142), [TC-038284](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L143), [TC-038286](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L145), [TC-038287](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L146), [TC-038288](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L147), [TC-038289](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L148), [TC-038290](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L149), [TC-038291](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L150), [TC-038292](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L151), [TC-038293](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L152), [TC-038294](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L153), [TC-038295](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L154), [TC-038296](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L155), [TC-038297](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L156), [TC-038298](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L157), [TC-038299](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L158), [TC-038300](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L159), [TC-038301](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L160), [TC-038302](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L161), [TC-038303](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L162), [TC-038304](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L163), [TC-038305](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L164), [TC-038306](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L165), [TC-038307](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L166), [TC-038308](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L167), [TC-038309](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L168), [TC-038310](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L169), [TC-038311](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L170), [TC-038312](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L171), [TC-038313](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L172), [TC-038314](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L173), [TC-038315](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L174), [TC-038316](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L175), [TC-038317](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L176), [TC-038318](#tc-038318), [TC-038319](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L178), [TC-038320](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L179), [TC-038321](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L180), [TC-038322](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L181), [TC-038323](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L182), [TC-038324](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L183), [TC-038326](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L184), [TC-038467](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L297), [TC-038468](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L298), [TC-038469](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L299), [TC-038470](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L300), [TC-038471](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L301), [TC-038472](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L302), [TC-038473](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L303), [TC-038474](#tc-038474), [TC-038475](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L305), [TC-038477](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L306), [TC-038478](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L307), [TC-038479](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L308), [TC-038480](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L309), [TC-038481](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L310), [TC-038482](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L311), [TC-038483](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L312), [TC-038484](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L313), [TC-038518](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L342), [TC-038519](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L343), [TC-038520](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L344), [TC-038522](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L345), [TC-038523](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L346), [TC-038524](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L347), [TC-038538](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L356), [TC-038539](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L357), [TC-038544](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L362), [TC-038545](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L363), [TC-038550](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L368), [TC-038551](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L369), [TC-038552](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L370), [TC-038553](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L371), [TC-038562](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L380), [TC-038563](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L381), [TC-038565](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L382), [TC-038566](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L383), [TC-038576](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L388), [TC-038577](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L389), [TC-038582](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L394), [TC-038583](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L395), [TC-038588](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L400), [TC-038590](#tc-038590), [TC-038591](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L402), [TC-038593](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L404), [TC-038596](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L407), [TC-038597](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L408), [TC-038598](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L409), [TC-038601](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L410), [TC-038602](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L411)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-038137](#tc-038137) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L3)) | `needs_client_input` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-038137.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step1.purchase.json), [TD-TC-038137.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step2.reversal.json) |
| [TC-038590](#tc-038590) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L401)) | `needs_client_input` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-038590.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038590.json) |
| [TC-038272](#tc-038272) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L132)) | `requires_review` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-038272.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step1.auth-only.json), [TD-TC-038272.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step2.completion.json), [TD-TC-038272.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step3.totals.json) |
| [TC-038318](#tc-038318) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L177)) | `requires_review` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-038318.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step1.auth-only.json), [TD-TC-038318.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step2.completion.json), [TD-TC-038318.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step3.totals.json) |
| [TC-038135](#tc-038135) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-038135.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step1.purchase.json), [TD-TC-038135.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step2.reversal.json) |
| [TC-038151](#tc-038151) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L17)) | `requires_review` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-038151.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038151.step1.purchase.json), [TD-TC-038151.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038151.step2.totals.json) |
| [TC-038474](#tc-038474) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L304)) | `requires_review` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-038474.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step1.return.json), [TD-TC-038474.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-038137 | - | [TD-TC-038137.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-038137 | - | [TD-TC-038137.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=1142516465D7F763, 9F36=BF8C, 9F37=0D38E3F3, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-038590 | - | [TD-TC-038590.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038590.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-038590 | - | [TD-TC-038590.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038590.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=CF565CA27D023847, 9F36=7E34, 9F37=D0ACD3AE, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-038590 | - | [TD-TC-038590.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038590.json#L54) → `EMV Request Data Segment → EMVChipData` | `22 tags, CVM 9F34 = 5E0302` | Contactless chip data reuses the contact tag set |
| TC-038272 | - | [TD-TC-038272.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-038272 | - | [TD-TC-038272.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=31B95AD755383315, 9F36=E654, 9F37=3857A434, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-038318 | - | [TD-TC-038318.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-038318 | - | [TD-TC-038318.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=29C085C1A385CE47, 9F36=E788, 9F37=97E33B86, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-038318 | - | [TD-TC-038318.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `22 tags, CVM 9F34 = 5E0302` | Contactless chip data reuses the contact tag set |
| TC-038135 | - | [TD-TC-038135.step1.purchase.json line 56](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step1.purchase.json#L56) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-038135 | - | [TD-TC-038135.step1.purchase.json line 59](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step1.purchase.json#L59) → `EMV Request Data Segment → EMVChipData` | `9F26=1D3FFC655BD8C33D, 9F36=263F, 9F37=9826147D, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-038151 | - | [TD-TC-038151.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038151.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-038151 | - | [TD-TC-038151.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038151.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=D6AF42846C8F2AB2, 9F36=443F, 9F37=40202A9B, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-038474 | - | [TD-TC-038474.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-038474 | - | [TD-TC-038474.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=4C509A2D5D99316C, 9F36=5D8C, 9F37=F9944B20, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |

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

[TC-038135](#tc-038135), [TC-038136](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L2), [TC-038137](#tc-038137), [TC-038138](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L4), [TC-038139](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L5), [TC-038140](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L6), [TC-038141](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L7), [TC-038142](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L8), [TC-038143](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L9), [TC-038144](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L10), [TC-038145](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L11), [TC-038146](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L12), [TC-038147](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L13), [TC-038148](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L14), [TC-038149](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L15), [TC-038150](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L16), [TC-038151](#tc-038151), [TC-038152](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L18), [TC-038154](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L19), [TC-038155](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L20), [TC-038156](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L21), [TC-038157](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L22), [TC-038158](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L23), [TC-038159](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L24), [TC-038160](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L25), [TC-038161](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L26), [TC-038162](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L27), [TC-038163](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L28), [TC-038164](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L29), [TC-038165](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L30), [TC-038166](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L31), [TC-038167](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L32), [TC-038168](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L33), [TC-038169](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L34), [TC-038170](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L35), [TC-038172](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L36), [TC-038173](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L37), [TC-038174](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L38), [TC-038175](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L39), [TC-038176](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L40), [TC-038177](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L41), [TC-038178](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L42), [TC-038179](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L43), [TC-038180](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L44), [TC-038181](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L45), [TC-038182](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L46), [TC-038183](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L47), [TC-038184](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L48), [TC-038185](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L49), [TC-038186](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L50), [TC-038187](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L51), [TC-038189](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L52), [TC-038190](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L53), [TC-038191](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L54), [TC-038192](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L55), [TC-038193](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L56), [TC-038194](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L57), [TC-038195](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L58), [TC-038196](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L59), [TC-038197](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L60), [TC-038198](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L61), [TC-038199](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L62), [TC-038200](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L63), [TC-038201](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L64), [TC-038202](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L65), [TC-038203](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L66), [TC-038204](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L67), [TC-038206](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L68), [TC-038207](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L69), [TC-038208](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L70), [TC-038209](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L71), [TC-038210](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L72), [TC-038211](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L73), [TC-038212](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L74), [TC-038213](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L75), [TC-038214](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L76), [TC-038215](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L77), [TC-038216](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L78), [TC-038217](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L79), [TC-038218](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L80), [TC-038219](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L81), [TC-038220](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L82), [TC-038221](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L83), [TC-038223](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L84), [TC-038224](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L85), [TC-038225](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L86), [TC-038226](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L87), [TC-038227](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L88), [TC-038228](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L89), [TC-038229](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L90), [TC-038230](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L91), [TC-038231](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L92), [TC-038232](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L93), [TC-038233](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L94), [TC-038234](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L95), [TC-038235](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L96), [TC-038236](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L97), [TC-038237](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L98), [TC-038238](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L99), [TC-038240](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L100), [TC-038241](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L101), [TC-038242](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L102), [TC-038243](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L103), [TC-038244](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L104), [TC-038245](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L105), [TC-038246](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L106), [TC-038247](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L107), [TC-038248](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L108), [TC-038249](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L109), [TC-038250](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L110), [TC-038251](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L111), [TC-038252](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L112), [TC-038253](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L113), [TC-038254](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L114), [TC-038255](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L115), [TC-038256](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L116), [TC-038257](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L117), [TC-038258](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L118), [TC-038259](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L119), [TC-038260](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L120), [TC-038261](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L121), [TC-038262](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L122), [TC-038263](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L123), [TC-038264](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L124), [TC-038265](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L125), [TC-038266](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L126), [TC-038267](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L127), [TC-038268](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L128), [TC-038269](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L129), [TC-038270](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L130), [TC-038271](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L131), [TC-038272](#tc-038272), [TC-038273](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L133), [TC-038274](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L134), [TC-038275](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L135), [TC-038276](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L136), [TC-038277](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L137), [TC-038278](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L138), [TC-038279](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L139), [TC-038280](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L140), [TC-038282](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L141), [TC-038283](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L142), [TC-038284](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L143), [TC-038285](#tc-038285), [TC-038286](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L145), [TC-038287](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L146), [TC-038288](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L147), [TC-038289](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L148), [TC-038290](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L149), [TC-038291](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L150), [TC-038292](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L151), [TC-038293](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L152), [TC-038294](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L153), [TC-038295](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L154), [TC-038296](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L155), [TC-038297](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L156), [TC-038298](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L157), [TC-038299](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L158), [TC-038300](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L159), [TC-038301](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L160), [TC-038302](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L161), [TC-038303](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L162), [TC-038304](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L163), [TC-038305](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L164), [TC-038306](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L165), [TC-038307](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L166), [TC-038308](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L167), [TC-038309](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L168), [TC-038310](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L169), [TC-038311](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L170), [TC-038312](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L171), [TC-038313](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L172), [TC-038314](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L173), [TC-038315](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L174), [TC-038316](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L175), [TC-038317](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L176), [TC-038318](#tc-038318), [TC-038319](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L178), [TC-038320](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L179), [TC-038321](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L180), [TC-038322](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L181), [TC-038323](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L182), [TC-038324](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L183), [TC-038326](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L184), [TC-038327](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L185), [TC-038329](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L186), [TC-038330](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L187), [TC-038331](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L188), [TC-038332](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L189), [TC-038333](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L190), [TC-038335](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L191), [TC-038336](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L192), [TC-038337](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L193), [TC-038338](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L194), [TC-038341](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L195), [TC-038342](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L196), [TC-038343](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L197), [TC-038344](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L198), [TC-038345](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L199), [TC-038346](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L200), [TC-038347](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L201), [TC-038348](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L202), [TC-038349](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L203), [TC-038350](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L204), [TC-038351](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L205), [TC-038352](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L206), [TC-038353](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L207), [TC-038354](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L208), [TC-038355](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L209), [TC-038357](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L210), [TC-038358](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L211), [TC-038359](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L212), [TC-038362](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L213), [TC-038364](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L214), [TC-038365](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L215), [TC-038366](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L216), [TC-038367](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L217), [TC-038368](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L218), [TC-038370](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L219), [TC-038371](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L220), [TC-038372](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L221), [TC-038373](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L222), [TC-038376](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L223), [TC-038377](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L224), [TC-038378](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L225), [TC-038379](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L226), [TC-038380](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L227), [TC-038381](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L228), [TC-038382](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L229), [TC-038383](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L230), [TC-038384](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L231), [TC-038385](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L232), [TC-038386](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L233), [TC-038387](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L234), [TC-038388](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L235), [TC-038389](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L236), [TC-038390](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L237), [TC-038392](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L238), [TC-038393](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L239), [TC-038394](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L240), [TC-038397](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L241), [TC-038399](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L242), [TC-038400](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L243), [TC-038401](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L244), [TC-038402](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L245), [TC-038403](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L246), [TC-038405](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L247), [TC-038406](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L248), [TC-038407](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L249), [TC-038408](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L250) and 161 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-038137](#tc-038137) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L3)) | `needs_client_input` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-038137.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step1.purchase.json), [TD-TC-038137.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step2.reversal.json) |
| [TC-038590](#tc-038590) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L401)) | `needs_client_input` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-038590.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038590.json) |
| [TC-038272](#tc-038272) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L132)) | `requires_review` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-038272.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step1.auth-only.json), [TD-TC-038272.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step2.completion.json), [TD-TC-038272.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step3.totals.json) |
| [TC-038318](#tc-038318) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L177)) | `requires_review` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-038318.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step1.auth-only.json), [TD-TC-038318.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step2.completion.json), [TD-TC-038318.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step3.totals.json) |
| [TC-038285](#tc-038285) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L144)) | `needs_client_input` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Shazam Debit card (transaction not supported) -> declined | [TD-TC-038285.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038285.json) |
| [TC-038135](#tc-038135) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-038135.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step1.purchase.json), [TD-TC-038135.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step2.reversal.json) |
| [TC-038151](#tc-038151) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L17)) | `requires_review` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-038151.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038151.step1.purchase.json), [TD-TC-038151.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038151.step2.totals.json) |
| [TC-038474](#tc-038474) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L304)) | `requires_review` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-038474.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step1.return.json), [TD-TC-038474.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-038137 | 1 | [TD-TC-038137.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5562294310901218` | Declared stand-in (awaiting_client_value): Account Number |
| TC-038137 | 1 | [TD-TC-038137.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `29042013178666463910` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-038137 | 1 | [TD-TC-038137.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `61FAB0E1EA7F3F835601962BDD1C0E583669` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-038137 | 2 | [TD-TC-038137.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5562294310901218` | Declared stand-in (awaiting_client_value): Account Number |
| TC-038137 | 2 | [TD-TC-038137.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `2904` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-038590 | 1 | [TD-TC-038590.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038590.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `2CC95EF5EF1F5C612334974299A3513567E7` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-038272 | 1 | [TD-TC-038272.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `5532440743868675` | Declared stand-in (awaiting_client_value): Account Number |
| TC-038272 | 1 | [TD-TC-038272.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `28022017277683792810` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-038272 | 1 | [TD-TC-038272.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `5184CED7C64E1D80FB0B92BE58D1AF314C0E` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-038272 | 2 | [TD-TC-038272.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | `5532440743868675` | Declared stand-in (awaiting_client_value): Account Number |
| TC-038272 | 2 | [TD-TC-038272.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `2802` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-038318 | 1 | [TD-TC-038318.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `5565438160923411` | Declared stand-in (awaiting_client_value): Account Number |
| TC-038318 | 1 | [TD-TC-038318.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `27052014122274496110` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-038318 | 1 | [TD-TC-038318.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `2C32D665F1409995B652D94C843FBFD814CB` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-038318 | 2 | [TD-TC-038318.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | `5565438160923411` | Declared stand-in (awaiting_client_value): Account Number |
| TC-038318 | 2 | [TD-TC-038318.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `2705` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-038285 | 1 | [TD-TC-038285.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038285.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533227883439808` | Declared stand-in (awaiting_client_value): Account Number |
| TC-038285 | 1 | [TD-TC-038285.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038285.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3207` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-038135 | 1 | [TD-TC-038135.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560874104763940` | Declared stand-in (awaiting_client_value): Account Number |
| TC-038135 | 1 | [TD-TC-038135.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `31012016324672540110` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-038135 | 1 | [TD-TC-038135.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `72B5FAC6DEB85054FCEC8AF159D1A28F7617` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-038135 | 2 | [TD-TC-038135.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560874104763940` | Declared stand-in (awaiting_client_value): Account Number |
| TC-038135 | 2 | [TD-TC-038135.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3101` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-038151 | 1 | [TD-TC-038151.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038151.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5562860205209170` | Declared stand-in (awaiting_client_value): Account Number |
| + 2 more with the same kind of finding: [TC-038151](#tc-038151), [TC-038474](#tc-038474) | | | | |

### Expected behavior

- Client to supply the value; recalculate the segment length when it is filled in.

### Why it matters

- Declared stand-in: test_data_meta/TD-TC-038137.step1.purchase.meta.json lists AccountNumber = '5562294310901218' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5562294310901218'.
- Declared stand-in: test_data_meta/TD-TC-038137.step1.purchase.meta.json lists CardDiscretionaryBlockData = '29042013178666463910' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '29042013178666463910'.
- Declared stand-in: test_data_meta/TD-TC-038137.step1.purchase.meta.json lists EncryptedPINBlockData = '61FAB0E1EA7F3F835601962BDD1C0E583669' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '61FAB0E1EA7F3F835601962BDD1C0E583669'.
- Declared stand-in: test_data_meta/TD-TC-038137.step2.reversal.meta.json lists AccountNumber = '5562294310901218' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5562294310901218'.
- Declared stand-in: test_data_meta/TD-TC-038137.step2.reversal.meta.json lists CardDiscretionaryBlockData = '2904' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '2904'.
- Declared stand-in: test_data_meta/TD-TC-038590.meta.json lists EncryptedPINBlockData = '2CC95EF5EF1F5C612334974299A3513567E7' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '2CC95EF5EF1F5C612334974299A3513567E7'.
- Declared stand-in: test_data_meta/TD-TC-038272.step1.auth-only.meta.json lists AccountNumber = '5532440743868675' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5532440743868675'.
- Declared stand-in: test_data_meta/TD-TC-038272.step1.auth-only.meta.json lists CardDiscretionaryBlockData = '28022017277683792810' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '28022017277683792810'.
- Declared stand-in: test_data_meta/TD-TC-038272.step1.auth-only.meta.json lists EncryptedPINBlockData = '5184CED7C64E1D80FB0B92BE58D1AF314C0E' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '5184CED7C64E1D80FB0B92BE58D1AF314C0E'.
- Declared stand-in: test_data_meta/TD-TC-038272.step2.completion.meta.json lists AccountNumber = '5532440743868675' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5532440743868675'.
- Declared stand-in: test_data_meta/TD-TC-038272.step2.completion.meta.json lists CardDiscretionaryBlockData = '2802' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '2802'.
- Declared stand-in: test_data_meta/TD-TC-038318.step1.auth-only.meta.json lists EncryptedPINBlockData = '2C32D665F1409995B652D94C843FBFD814CB' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '2C32D665F1409995B652D94C843FBFD814CB'.
- Declared stand-in: test_data_meta/TD-TC-038285.meta.json lists AccountNumber = '5533227883439808' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5533227883439808'.
- Declared stand-in: test_data_meta/TD-TC-038285.meta.json lists CardDiscretionaryBlockData = '3207' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '3207'.
- Declared stand-in: test_data_meta/TD-TC-038135.step1.purchase.meta.json lists EncryptedPINBlockData = '72B5FAC6DEB85054FCEC8AF159D1A28F7617' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '72B5FAC6DEB85054FCEC8AF159D1A28F7617'.
- Declared stand-in: test_data_meta/TD-TC-038151.step1.purchase.meta.json lists EncryptedPINBlockData = '733A0435799E36368DBD005624557F60D1C1' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '733A0435799E36368DBD005624557F60D1C1'.
- Declared stand-in: test_data_meta/TD-TC-038474.step1.return.meta.json lists AccountNumber = '5568974959288217' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5568974959288217'.
- Declared stand-in: test_data_meta/TD-TC-038474.step1.return.meta.json lists CardDiscretionaryBlockData = '32042013049835028110' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '32042013049835028110'.
- Declared stand-in: test_data_meta/TD-TC-038474.step1.return.meta.json lists EncryptedPINBlockData = '9240727BE39E9369B57C368FA5C47539BE45' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '9240727BE39E9369B57C368FA5C47539BE45'.

### Acceptance criteria

- Client to supply the value; recalculate the segment length when it is filled in.

**Test data excerpt - [TC-038137](#tc-038137), step 1, `TD-TC-038137.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 14
"AccountNumber": "5562294310901218",
// expected
"AccountNumber": "5562294310901218",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
// actual - line 15
"CardDiscretionaryBlockData": "29042013178666463910",
// expected
"CardDiscretionaryBlockData": "29042013178666463910",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
// actual - line 16
"EncryptedPINBlockData": "61FAB0E1EA7F3F835601962BDD1C0E583669",
// expected
"EncryptedPINBlockData": "61FAB0E1EA7F3F835601962BDD1C0E583669",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d9"></a>

## Defect 9: Other points to confirm

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 2 shown (23 in the run) · **Defect id:** S-05 (also in 27-11 (76 test cases))

<details><summary>All 23 test cases of the run with this defect (click to expand)</summary>

[TC-038241](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L101), [TC-038259](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L119), [TC-038260](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L120), [TC-038263](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L123), [TC-038264](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L124), [TC-038265](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L125), [TC-038266](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L126), [TC-038267](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L127), [TC-038268](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L128), [TC-038269](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L129), [TC-038272](#tc-038272), [TC-038278](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L138), [TC-038304](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L163), [TC-038305](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L164), [TC-038309](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L168), [TC-038310](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L169), [TC-038311](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L170), [TC-038312](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L171), [TC-038313](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L172), [TC-038314](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L173), [TC-038315](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L174), [TC-038318](#tc-038318), [TC-038322](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L181)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-038272](#tc-038272) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L132)) | `requires_review` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-038272.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step1.auth-only.json), [TD-TC-038272.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step2.completion.json), [TD-TC-038272.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step3.totals.json) |
| [TC-038318](#tc-038318) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L177)) | `requires_review` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-038318.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step1.auth-only.json), [TD-TC-038318.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step2.completion.json), [TD-TC-038318.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-038272 | 2 | TD-TC-038272.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |
| TC-038318 | 2 | TD-TC-038318.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |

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

[TC-038150](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L16), [TC-038151](#tc-038151), [TC-038168](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L33), [TC-038169](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L34), [TC-038186](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L50), [TC-038187](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L51), [TC-038203](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L66), [TC-038204](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L67), [TC-038220](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L82), [TC-038221](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L83), [TC-038237](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L98), [TC-038238](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L99), [TC-038271](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L131), [TC-038272](#tc-038272), [TC-038273](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L133), [TC-038317](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L176), [TC-038318](#tc-038318), [TC-038319](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L178), [TC-038353](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L207), [TC-038354](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L208), [TC-038355](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L209), [TC-038388](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L235), [TC-038389](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L236), [TC-038390](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L237), [TC-038423](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L263), [TC-038424](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L264), [TC-038425](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L265), [TC-038458](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L291), [TC-038459](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L292), [TC-038460](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L293), [TC-038473](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L303), [TC-038474](#tc-038474), [TC-038482](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L311), [TC-038483](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L312), [TC-038491](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L319), [TC-038492](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L320), [TC-038499](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L326), [TC-038500](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L327), [TC-038507](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L333), [TC-038508](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L334), [TC-038515](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L340), [TC-038516](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L341), [TC-038519](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L343), [TC-038523](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L346), [TC-038527](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L349), [TC-038530](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L351), [TC-038533](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L353), [TC-038536](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L355)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-038272](#tc-038272) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L132)) | `requires_review` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-038272.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step1.auth-only.json), [TD-TC-038272.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step2.completion.json), [TD-TC-038272.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step3.totals.json) |
| [TC-038318](#tc-038318) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L177)) | `requires_review` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-038318.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step1.auth-only.json), [TD-TC-038318.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step2.completion.json), [TD-TC-038318.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step3.totals.json) |
| [TC-038151](#tc-038151) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L17)) | `requires_review` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-038151.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038151.step1.purchase.json), [TD-TC-038151.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038151.step2.totals.json) |
| [TC-038474](#tc-038474) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L304)) | `requires_review` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-038474.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step1.return.json), [TD-TC-038474.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-038272 | 3 | [TD-TC-038272.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step3.totals.json#L5) → `Totals Data Segment` | `ZWZQ668P, 3156JSH8, USSA4L6M` | The device version fields of the Totals Request are generated values |
| TC-038318 | 3 | [TD-TC-038318.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step3.totals.json#L5) → `Totals Data Segment` | `OPL7WJKH, AO0X2UC2, M84ZGCZA` | The device version fields of the Totals Request are generated values |
| TC-038151 | 2 | [TD-TC-038151.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038151.step2.totals.json#L5) → `Totals Data Segment` | `B4S3SDZU, G75AF3WW, DJSBA38R` | The device version fields of the Totals Request are generated values |
| TC-038474 | 2 | [TD-TC-038474.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step2.totals.json#L5) → `Totals Data Segment` | `48WBC5XG, LRAUAUZS, DW77IQXV` | The device version fields of the Totals Request are generated values |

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

**Test data excerpt - [TC-038272](#tc-038272), step 3, `TD-TC-038272.step3.totals.json` (selected fields, actual then expected):**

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

[TC-038272](#tc-038272), [TC-038318](#tc-038318), [TC-038354](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L208), [TC-038389](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L236), [TC-038424](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L264), [TC-038459](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L292)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-038272](#tc-038272) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L132)) | `requires_review` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-038272.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step1.auth-only.json), [TD-TC-038272.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step2.completion.json), [TD-TC-038272.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step3.totals.json) |
| [TC-038318](#tc-038318) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L177)) | `requires_review` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-038318.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step1.auth-only.json), [TD-TC-038318.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step2.completion.json), [TD-TC-038318.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-038272 | 3 | [TD-TC-038272.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step3.totals.json#L5) → `Totals Data Segment` | `DB  ` | The Authorization Only step has no AO bucket in the totals |
| TC-038318 | 3 | [TD-TC-038318.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step3.totals.json#L5) → `Totals Data Segment` | `DB  ` | The Authorization Only step has no AO bucket in the totals |

### Expected behavior

- Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.

### Why it matters

- Section 12.6 lists Preauthorization (AO) as bucket 4, and the grand total leaves the AO bucket out. This flow has an approved Authorization Only, but only the DB bucket is sent. ATL105 says cancellations subtract from the AO bucket; it does not say whether a completed authorization stays in it.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" ([ATL105 text line 3719](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3719))

**Test data excerpt - [TC-038272](#tc-038272), step 3, `TD-TC-038272.step3.totals.json` (selected fields, actual then expected):**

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

[TC-038135](#tc-038135), [TC-038143](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L9), [TC-038144](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L10), [TC-038145](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L11), [TC-038147](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L13), [TC-038148](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L14), [TC-038149](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L15), [TC-038150](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L16), [TC-038161](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L26), [TC-038162](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L27), [TC-038163](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L28), [TC-038165](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L30), [TC-038166](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L31), [TC-038167](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L32), [TC-038168](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L33), [TC-038179](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L43), [TC-038180](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L44), [TC-038181](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L45), [TC-038183](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L47), [TC-038184](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L48), [TC-038185](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L49), [TC-038186](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L50), [TC-038196](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L59), [TC-038197](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L60), [TC-038198](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L61), [TC-038200](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L63), [TC-038201](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L64), [TC-038202](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L65), [TC-038203](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L66), [TC-038213](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L75), [TC-038214](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L76), [TC-038215](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L77), [TC-038217](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L79), [TC-038218](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L80), [TC-038219](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L81), [TC-038220](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L82), [TC-038230](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L91), [TC-038231](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L92), [TC-038232](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L93), [TC-038234](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L95), [TC-038235](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L96), [TC-038236](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L97), [TC-038237](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L98), [TC-038240](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L100), [TC-038262](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L122), [TC-038264](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L124), [TC-038265](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L125), [TC-038270](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L130), [TC-038271](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L131), [TC-038286](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L145), [TC-038308](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L167), [TC-038310](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L169), [TC-038311](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L170), [TC-038316](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L175), [TC-038317](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L176), [TC-038346](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L200), [TC-038348](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L202), [TC-038349](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L203), [TC-038352](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L206), [TC-038353](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L207), [TC-038381](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L228), [TC-038383](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L230), [TC-038384](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L231), [TC-038387](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L234), [TC-038388](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L235), [TC-038416](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L256), [TC-038418](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L258), [TC-038419](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L259), [TC-038422](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L262), [TC-038423](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L263), [TC-038451](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L284), [TC-038453](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L286), [TC-038454](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L287), [TC-038457](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L290), [TC-038458](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L291), [TC-038467](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L297), [TC-038468](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L298), [TC-038469](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L299), [TC-038470](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L300), [TC-038471](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L301), [TC-038472](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L302), [TC-038473](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L303), [TC-038474](#tc-038474), [TC-038475](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L305), [TC-038477](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L306), [TC-038478](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L307), [TC-038479](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L308), [TC-038480](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L309), [TC-038481](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L310), [TC-038482](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L311), [TC-038483](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L312), [TC-038484](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L313), [TC-038486](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L314), [TC-038487](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L315), [TC-038488](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L316), [TC-038489](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L317), [TC-038490](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L318), [TC-038491](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L319), [TC-038492](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L320), [TC-038494](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L321), [TC-038495](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L322), [TC-038496](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L323), [TC-038497](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L324), [TC-038498](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L325), [TC-038499](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L326), [TC-038500](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L327), [TC-038502](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L328), [TC-038503](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L329), [TC-038504](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L330), [TC-038505](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L331), [TC-038506](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L332), [TC-038507](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L333), [TC-038508](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L334), [TC-038510](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L335), [TC-038511](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L336), [TC-038512](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L337), [TC-038513](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L338), [TC-038514](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L339), [TC-038515](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L340), [TC-038516](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L341), [TC-038518](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L342), [TC-038519](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L343), [TC-038520](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L344), [TC-038522](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L345), [TC-038523](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L346), [TC-038524](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L347), [TC-038526](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L348), [TC-038527](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L349), [TC-038529](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L350), [TC-038530](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L351), [TC-038532](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L352), [TC-038533](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L353), [TC-038535](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L354), [TC-038536](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L355), [TC-038551](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L369), [TC-038553](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L371), [TC-038555](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L373), [TC-038557](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L375), [TC-038559](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L377), [TC-038561](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L379), [TC-038576](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L388), [TC-038577](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L389), [TC-038578](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L390), [TC-038579](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L391), [TC-038580](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L392), [TC-038581](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L393)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-038135](#tc-038135) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-038135.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step1.purchase.json), [TD-TC-038135.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step2.reversal.json) |
| [TC-038474](#tc-038474) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L304)) | `requires_review` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-038474.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step1.return.json), [TD-TC-038474.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-038135 | - | test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)` | `expected_response.response_code (step 2)` = `null` | The test case accepts several Response Codes instead of one |
| TC-038474 | - | test case record [test_cases.jsonl line 304](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L304) → `step 1 expected_response` | `step 1 expected_response` = `null` | The test case does not state the expected Response Code |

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

[TC-038474](#tc-038474), [TC-038483](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L312), [TC-038492](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L320), [TC-038500](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L327), [TC-038508](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L334), [TC-038516](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L341)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-038474](#tc-038474) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L304)) | `requires_review` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-038474.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step1.return.json), [TD-TC-038474.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-038474 | 2 | [TD-TC-038474.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

### Why it matters

- Section 9.2: a Merchandise Return increases the count and decreases the dollar amount, so the card bucket nets to count 00001 and amount -$15.00. Card Type Total Amount (Element 15) is a fixed-length unsigned 8-digit amount and ATL105 does not say how a negative net amount is sent; the file sends 00000000.

### Acceptance criteria

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places" ([ATL105 text line 21868](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21868))

**Test data excerpt - [TC-038474](#tc-038474), step 2, `TD-TC-038474.step2.totals.json` (selected fields, actual then expected):**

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

[TC-038243](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L103), [TC-038250](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L110), [TC-038251](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L111), [TC-038261](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L121), [TC-038288](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L147), [TC-038295](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L154), [TC-038296](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L155), [TC-038306](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L165), [TC-038327](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L185), [TC-038335](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L191), [TC-038345](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L199), [TC-038362](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L213), [TC-038370](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L219), [TC-038380](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L227), [TC-038397](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L241), [TC-038405](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L247), [TC-038415](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L255), [TC-038432](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L269), [TC-038440](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L275), [TC-038450](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L283), [TC-038588](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L400), [TC-038590](#tc-038590), [TC-038591](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L402), [TC-038592](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L403), [TC-038593](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L404), [TC-038595](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L406), [TC-038596](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L407), [TC-038597](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L408), [TC-038598](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L409), [TC-038601](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L410), [TC-038602](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L411), [TC-038603](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L412)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-038590](#tc-038590) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L401)) | `needs_client_input` | BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined | Account Number one byte over its documented maximum length (24) | [TD-TC-038590.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038590.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-038590 | - | test case record [test_cases.jsonl line 401](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L401) → `spec_basis[1]` | `spec_basis[1]` = `p.363: "Account Number: ANS max 24"` | The quote cited for p.363 is not word-for-word in ATL105 |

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
| Information | Join Account Number and expiry with '=' in the wire message | [TC-038137](#tc-038137), [TC-038272](#tc-038272), [TC-038318](#tc-038318), [TC-038285](#tc-038285), [TC-038135](#tc-038135) | `5562294310901218 / 2904` | [TD-TC-038137.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step2.reversal.json#L14), [TD-TC-038137.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5562294310901218=2904. No change in the test data. |
| Intended violation of a negative test (correct) | Step 2: same sequence number as the original - check failed | [TC-038137](#tc-038137) | `000002` | [TD-TC-038137.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `381371`). |
| Intended violation of a negative test (correct) | Account Number is not valid | [TC-038590](#tc-038590) | `AAAAAAAAAAAAAAAAAAAAAAAAA` | [TD-TC-038590.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038590.json#L14) → `Standard Message Data Segment → AccountNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).`). |
| Intended violation of a negative test (correct) | Approval Number is empty | [TC-038285](#tc-038285) | `(empty)` | [TD-TC-038285.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038285.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Approval Number.`). |
| Intended violation of a negative test (correct) | Segment 100 is missing | [TC-038594](#tc-038594) | `(absent)` | TD-TC-038594.json | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Add Segment 100.`). |

<a id="test-data"></a>

## Test data - actual and expected, per test case

For each test case: its findings (actual value, where it is, what it should be), the test data as delivered (click to expand) and the expected test data - the same file with every change; each changed line ends with a `//` comment naming the defect id. Values in `<...>` must come from the client, BUYPASS or the previous response.

<a id="tc-038137"></a>

### TC-038137 (BR64_TS1_TC5) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8011` (Purchase reversal), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 3](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L3) · **Every field against ATL105:** [Result_MD_Folder/TC-038137.md](Result_MD_Folder/TC-038137.md) · **Step-by-step guide:** [TC-038137-Manual-Validation.md](Manual%20Validation/TC-038137-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-038137.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8011` | [TD-TC-038137.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '011' = see Appendix E. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-038137.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=1142516465D7F763, 9F36=BF8C, 9F37=0D38E3F3, 95=8000008000` | [TD-TC-038137.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-038137.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step1.purchase.json#L9), [TD-TC-038137.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5562294310901218` | [TD-TC-038137.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `29042013178666463910` | [TD-TC-038137.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `61FAB0E1EA7F3F835601962BDD1C0E583669` | [TD-TC-038137.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5562294310901218` | [TD-TC-038137.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2904` | [TD-TC-038137.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-038137.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `381371`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5562294310901218 / 2904` | [TD-TC-038137.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step2.reversal.json#L14), [TD-TC-038137.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5562294310901218=2904. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-038137.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5562294310901218",
      "CardDiscretionaryBlockData": "29042013178666463910",
      "EncryptedPINBlockData": "61FAB0E1EA7F3F835601962BDD1C0E583669",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "381371",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601089C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26081142516465D7F7639F2701809F3303E0F0C89F34035E03029F3501229F3602BF8C9F37040D38E3F39F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-038137.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5562294310901218",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "29042013178666463910",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "61FAB0E1EA7F3F835601962BDD1C0E583669",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "381371",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601089C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26081142516465D7F7639F2701809F3303E0F0C89F34035E03029F3501229F3602BF8C9F37040D38E3F39F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-038137.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5562294310901218",
      "CardDiscretionaryBlockData": "2904",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "WRLD7A",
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

<details open><summary>Test data - expected, step 2: TD-TC-038137.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5562294310901218",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2904",  // INFO: the wire message sends AccountNumber '=' this value: 5562294310901218=2904; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('381371') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "WRLD7A",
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

<a id="tc-038590"></a>

### TC-038590 (BR64_TS20_TC1) - Account Number one byte over its documented maximum length (24)

**Test name:** BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined. **What the test does:** step 1 sends `E011` (Balance Inquiry), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 401](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L401) · **Every field against ATL105:** [Result_MD_Folder/TC-038590.md](Result_MD_Folder/TC-038590.md) · **Step-by-step guide:** [TC-038590-Manual-Validation.md](Manual%20Validation/TC-038590-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `E011` | [TD-TC-038590.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038590.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'E' = Balance Inquiry; Card Type '011' = see Appendix E. |
| D-09 | The card data is empty (Card Discretionary Block Data) | Test data defect | `(empty)` | [TD-TC-038590.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038590.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field. |
| Q-03 | The quote cited for p.363 is not word-for-word in ATL105 | Citation issue | `spec_basis[1]` = `p.363: "Account Number: ANS max 24"` | test case record [test_cases.jsonl line 401](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L401) → `spec_basis[1]` | Quote the text exactly as it appears on the page. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-038590.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038590.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=CF565CA27D023847, 9F36=7E34, 9F37=D0ACD3AE, 95=8000008000` | [TD-TC-038590.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038590.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-04 | Contactless chip data reuses the contact tag set | Awaiting client input / run-time value | `22 tags, CVM 9F34 = 5E0302` | [TD-TC-038590.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038590.json#L54) → `EMV Request Data Segment → EMVChipData` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-038590.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038590.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `2CC95EF5EF1F5C612334974299A3513567E7` | [TD-TC-038590.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038590.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Account Number is not valid | Intended violation of a negative test (correct) | `AAAAAAAAAAAAAAAAAAAAAAAAA` | [TD-TC-038590.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038590.json#L14) → `Standard Message Data Segment → AccountNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).`). |

<details><summary>Test data - actual, step 1: TD-TC-038590.json (click to expand)</summary>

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
      "EncryptedPINBlockData": "2CC95EF5EF1F5C612334974299A3513567E7",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "385901",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601039C01319F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608CF565CA27D0238479F2701809F3303E0F0C89F34035E03029F3501229F36027E349F3704D0ACD3AE9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-038590.json (changed lines end with //)</summary>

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
      "EncryptedPINBlockData": "2CC95EF5EF1F5C612334974299A3513567E7",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "385901",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601039C01319F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608CF565CA27D0238479F2701809F3303E0F0C89F34035E03029F3501229F36027E349F3704D0ACD3AE9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-038272"></a>

### TC-038272 (BR64_TS7_TC34) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3011` (POS Authorization Only), expected Response Code `2`; step 2 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 132](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L132) · **Every field against ATL105:** [Result_MD_Folder/TC-038272.md](Result_MD_Folder/TC-038272.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `3011` | [TD-TC-038272.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '011' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-038272.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `DB  ` | [TD-TC-038272.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-038272.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-038272.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=31B95AD755383315, 9F36=E654, 9F37=3857A434, 95=8000008000` | [TD-TC-038272.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `ZWZQ668P, 3156JSH8, USSA4L6M` | [TD-TC-038272.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-038272.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step1.auth-only.json#L9), [TD-TC-038272.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532440743868675` | [TD-TC-038272.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `28022017277683792810` | [TD-TC-038272.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `5184CED7C64E1D80FB0B92BE58D1AF314C0E` | [TD-TC-038272.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532440743868675` | [TD-TC-038272.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2802` | [TD-TC-038272.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-038272.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `DB  ` | [TD-TC-038272.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5532440743868675 / 2802` | [TD-TC-038272.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step2.completion.json#L14), [TD-TC-038272.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5532440743868675=2802. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-038272.step1.auth-only.json (click to expand)</summary>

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
      "AccountNumber": "5532440743868675",
      "CardDiscretionaryBlockData": "28022017277683792810",
      "EncryptedPINBlockData": "5184CED7C64E1D80FB0B92BE58D1AF314C0E",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "382721",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601149C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260831B95AD7553833159F2701809F3303E0F0C89F34035E03029F3501229F3602E6549F37043857A4349F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-038272.step1.auth-only.json (changed lines end with //)</summary>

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
      "AccountNumber": "5532440743868675",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "28022017277683792810",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "5184CED7C64E1D80FB0B92BE58D1AF314C0E",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "382721",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601149C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260831B95AD7553833159F2701809F3303E0F0C89F34035E03029F3501229F3602E6549F37043857A4349F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-038272.step2.completion.json (click to expand)</summary>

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
      "AccountNumber": "5532440743868675",
      "CardDiscretionaryBlockData": "2802",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "382721",
      "ApprovalNumber": "WW3WQQ",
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

<details open><summary>Test data - expected, step 2: TD-TC-038272.step2.completion.json (changed lines end with //)</summary>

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
      "AccountNumber": "5532440743868675",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2802",  // INFO: the wire message sends AccountNumber '=' this value: 5532440743868675=2802; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "382721",
      "ApprovalNumber": "WW3WQQ",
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

<details><summary>Test data - actual, step 3: TD-TC-038272.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "ZWZQ668P",
      "SoftwareVersion": "3156JSH8",
      "FirmwareVersion": "USSA4L6M",
      "SequenceNumber": "382722",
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

<details open><summary>Test data - expected, step 3: TD-TC-038272.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "ZWZQ668P",
      "SoftwareVersion": "3156JSH8",
      "FirmwareVersion": "USSA4L6M",
      "SequenceNumber": "382722",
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

<a id="tc-038318"></a>

### TC-038318 (BR64_TS8_TC32) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3011` (POS Authorization Only), expected Response Code `2`; step 2 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 177](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L177) · **Every field against ATL105:** [Result_MD_Folder/TC-038318.md](Result_MD_Folder/TC-038318.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `3011` | [TD-TC-038318.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '011' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-038318.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `DB  ` | [TD-TC-038318.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-038318.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-038318.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=29C085C1A385CE47, 9F36=E788, 9F37=97E33B86, 95=8000008000` | [TD-TC-038318.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-04 | Contactless chip data reuses the contact tag set | Awaiting client input / run-time value | `22 tags, CVM 9F34 = 5E0302` | [TD-TC-038318.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `OPL7WJKH, AO0X2UC2, M84ZGCZA` | [TD-TC-038318.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-038318.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step1.auth-only.json#L9), [TD-TC-038318.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5565438160923411` | [TD-TC-038318.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `27052014122274496110` | [TD-TC-038318.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `2C32D665F1409995B652D94C843FBFD814CB` | [TD-TC-038318.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5565438160923411` | [TD-TC-038318.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2705` | [TD-TC-038318.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-038318.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `DB  ` | [TD-TC-038318.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5565438160923411 / 2705` | [TD-TC-038318.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step2.completion.json#L14), [TD-TC-038318.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5565438160923411=2705. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-038318.step1.auth-only.json (click to expand)</summary>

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
      "AccountNumber": "5565438160923411",
      "CardDiscretionaryBlockData": "27052014122274496110",
      "EncryptedPINBlockData": "2C32D665F1409995B652D94C843FBFD814CB",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "383181",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601059C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260829C085C1A385CE479F2701809F3303E0F0C89F34035E03029F3501229F3602E7889F370497E33B869F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-038318.step1.auth-only.json (changed lines end with //)</summary>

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
      "AccountNumber": "5565438160923411",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "27052014122274496110",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "2C32D665F1409995B652D94C843FBFD814CB",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "383181",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601059C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260829C085C1A385CE479F2701809F3303E0F0C89F34035E03029F3501229F3602E7889F370497E33B869F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-038318.step2.completion.json (click to expand)</summary>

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
      "AccountNumber": "5565438160923411",
      "CardDiscretionaryBlockData": "2705",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "383181",
      "ApprovalNumber": "6PQKBW",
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

<details open><summary>Test data - expected, step 2: TD-TC-038318.step2.completion.json (changed lines end with //)</summary>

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
      "AccountNumber": "5565438160923411",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2705",  // INFO: the wire message sends AccountNumber '=' this value: 5565438160923411=2705; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "383181",
      "ApprovalNumber": "6PQKBW",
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

<details><summary>Test data - actual, step 3: TD-TC-038318.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "OPL7WJKH",
      "SoftwareVersion": "AO0X2UC2",
      "FirmwareVersion": "M84ZGCZA",
      "SequenceNumber": "383182",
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

<details open><summary>Test data - expected, step 3: TD-TC-038318.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "OPL7WJKH",
      "SoftwareVersion": "AO0X2UC2",
      "FirmwareVersion": "M84ZGCZA",
      "SequenceNumber": "383182",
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

<a id="tc-038285"></a>

### TC-038285 (BR64_TS7_TC46) - Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Shazam Debit card (transaction not supported) -> declined

**Test name:** BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm). **What the test does:** step 1 sends `C011` (Mail/Phone Reversal), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 144](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L144) · **Every field against ATL105:** [Result_MD_Folder/TC-038285.md](Result_MD_Folder/TC-038285.md) · **Step-by-step guide:** [TC-038285-Manual-Validation.md](Manual%20Validation/TC-038285-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `C011` | [TD-TC-038285.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038285.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '011' = see Appendix E. |
| C-02 | The rule this negative test claims to break is not in ATL105 | Test case defect | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Shazam Debit card (transaction not supported) -> declined`; expected Response Code `1` | test case record [test_cases.jsonl line 144](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L144) → `test_objective` | Remove or rewrite the test around a rule ATL105 states. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-038285.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038285.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533227883439808` | [TD-TC-038285.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038285.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3207` | [TD-TC-038285.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038285.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Approval Number is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-038285.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038285.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Approval Number.`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5533227883439808 / 3207` | [TD-TC-038285.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038285.json#L14), [TD-TC-038285.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038285.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5533227883439808=3207. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-038285.json (click to expand)</summary>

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
      "AccountNumber": "5533227883439808",
      "CardDiscretionaryBlockData": "3207",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "382851",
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

<details open><summary>Test data - expected, step 1: TD-TC-038285.json (changed lines end with //)</summary>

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
      "AccountNumber": "5533227883439808",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3207",  // INFO: the wire message sends AccountNumber '=' this value: 5533227883439808=3207; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "382851",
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

<a id="tc-038135"></a>

### TC-038135 (BR64_TS1_TC3) - Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier

**Test name:** BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved. **What the test does:** step 1 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8011` (Purchase reversal), expected Response Code 0/2.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L1) · **Every field against ATL105:** [Result_MD_Folder/TC-038135.md](Result_MD_Folder/TC-038135.md) · **Step-by-step guide:** [TC-038135-Manual-Validation.md](Manual%20Validation/TC-038135-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-038135.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `8011` | [TD-TC-038135.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '011' = see Appendix E. |
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 2)` = `null` | test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-038135.step1.purchase.json line 56](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step1.purchase.json#L56) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=1D3FFC655BD8C33D, 9F36=263F, 9F37=9826147D, 95=8000008000` | [TD-TC-038135.step1.purchase.json line 59](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step1.purchase.json#L59) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-038135.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step1.purchase.json#L9), [TD-TC-038135.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560874104763940` | [TD-TC-038135.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `31012016324672540110` | [TD-TC-038135.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `72B5FAC6DEB85054FCEC8AF159D1A28F7617` | [TD-TC-038135.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560874104763940` | [TD-TC-038135.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3101` | [TD-TC-038135.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560874104763940 / 3101` | [TD-TC-038135.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step2.reversal.json#L14), [TD-TC-038135.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560874104763940=3101. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-038135.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5560874104763940",
      "CardDiscretionaryBlockData": "31012016324672540110",
      "EncryptedPINBlockData": "72B5FAC6DEB85054FCEC8AF159D1A28F7617",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "381351",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601059C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26081D3FFC655BD8C33D9F2701809F3303E0F0C89F34035E03029F3501229F3602263F9F37049826147D9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-038135.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560874104763940",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "31012016324672540110",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "72B5FAC6DEB85054FCEC8AF159D1A28F7617",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "381351",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601059C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26081D3FFC655BD8C33D9F2701809F3303E0F0C89F34035E03029F3501229F3602263F9F37049826147D9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-038135.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5560874104763940",
      "CardDiscretionaryBlockData": "3101",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "381351",
      "ApprovalNumber": "6JDPUI",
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

<details open><summary>Test data - expected, step 2: TD-TC-038135.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560874104763940",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3101",  // INFO: the wire message sends AccountNumber '=' this value: 5560874104763940=3101; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "381351",
      "ApprovalNumber": "6JDPUI",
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

<a id="tc-038151"></a>

### TC-038151 (BR64_TS1_TC19) - Running total / state: Purchase/Capture approved -> Totals Request

**Test name:** BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 17](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L17) · **Every field against ATL105:** [Result_MD_Folder/TC-038151.md](Result_MD_Folder/TC-038151.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-038151.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038151.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `DB  ` | [TD-TC-038151.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038151.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-038151.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038151.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=D6AF42846C8F2AB2, 9F36=443F, 9F37=40202A9B, 95=8000008000` | [TD-TC-038151.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038151.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `B4S3SDZU, G75AF3WW, DJSBA38R` | [TD-TC-038151.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038151.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-038151.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038151.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5562860205209170` | [TD-TC-038151.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038151.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `29092011420137493310` | [TD-TC-038151.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038151.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `733A0435799E36368DBD005624557F60D1C1` | [TD-TC-038151.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038151.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-038151.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5562860205209170",
      "CardDiscretionaryBlockData": "29092011420137493310",
      "EncryptedPINBlockData": "733A0435799E36368DBD005624557F60D1C1",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "381511",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601269C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608D6AF42846C8F2AB29F2701809F3303E0F0C89F34035E03029F3501229F3602443F9F370440202A9B9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-038151.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5562860205209170",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "29092011420137493310",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "733A0435799E36368DBD005624557F60D1C1",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "381511",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601269C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608D6AF42846C8F2AB29F2701809F3303E0F0C89F34035E03029F3501229F3602443F9F370440202A9B9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-038151.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "B4S3SDZU",
      "SoftwareVersion": "G75AF3WW",
      "FirmwareVersion": "DJSBA38R",
      "SequenceNumber": "381512",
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

<details open><summary>Test data - expected, step 2: TD-TC-038151.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "B4S3SDZU",
      "SoftwareVersion": "G75AF3WW",
      "FirmwareVersion": "DJSBA38R",
      "SequenceNumber": "381512",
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

<a id="tc-038594"></a>

### TC-038594 (BR64_TS2_TC1) - required segment 100 Standard Message Data Segment omitted

**Test name:** BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined. **What the test does:** step 1 sends `` (?), expected Response Code `1`.

**Status:** `ready` · **AI result:** REVIEW - Yes, after the points to confirm are answered · **Test case record:** [test_cases.jsonl line 405](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L405) · **Every field against ATL105:** [Result_MD_Folder/TC-038594.md](Result_MD_Folder/TC-038594.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| C-07 | The 'different terminal' is a generated value not set up at BUYPASS | To confirm with BUYPASS / SME | `None` | [TD-TC-038594.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038594.json) → `Standard Message Data Segment → TerminalIdentifier` | Use a second real terminal of the same merchant. |
| N-01 | Segment 100 is missing | Intended violation of a negative test (correct) | `(absent)` | TD-TC-038594.json | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Add Segment 100.`). |

<details><summary>Test data - actual, step 1: TD-TC-038594.json (click to expand)</summary>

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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601199C01009F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26085A3063C8E62649D29F2701809F3303E0F0C89F34035E03029F3501229F3602D9AA9F3704756EFF7F9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-038594.json (changed lines end with //)</summary>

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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601199C01009F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26085A3063C8E62649D29F2701809F3303E0F0C89F34035E03029F3501229F3602D9AA9F3704756EFF7F9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-038474"></a>

### TC-038474 (BR64_TS13_TC9) - Running total / state: Merchandise Return approved -> Totals Request

**Test name:** BUYPASS ATL105 Shazam Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `7011` (Merchandise return), expected Response Code 0/2; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 304](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L304) · **Every field against ATL105:** [Result_MD_Folder/TC-038474.md](Result_MD_Folder/TC-038474.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `7011` | [TD-TC-038474.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '7' = Merchandise return; Card Type '011' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `DB  ` | [TD-TC-038474.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 1 expected_response` = `null` | test case record [test_cases.jsonl line 304](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L304) → `step 1 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-038474.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=4C509A2D5D99316C, 9F36=5D8C, 9F37=F9944B20, 95=8000008000` | [TD-TC-038474.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `48WBC5XG, LRAUAUZS, DW77IQXV` | [TD-TC-038474.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-038474.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5568974959288217` | [TD-TC-038474.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `32042013049835028110` | [TD-TC-038474.step1.return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step1.return.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `9240727BE39E9369B57C368FA5C47539BE45` | [TD-TC-038474.step1.return.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step1.return.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-06 | The totals do not match the transactions of the flow | To confirm with BUYPASS / SME | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-038474.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step2.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS how a negative net amount is reported in the Totals Request. |

<details><summary>Test data - actual, step 1: TD-TC-038474.step1.return.json (click to expand)</summary>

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
      "AccountNumber": "5568974959288217",
      "CardDiscretionaryBlockData": "32042013049835028110",
      "EncryptedPINBlockData": "9240727BE39E9369B57C368FA5C47539BE45",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "384741",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601229C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26084C509A2D5D99316C9F2701809F3303E0F0C89F34035E03029F3501229F36025D8C9F3704F9944B209F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-038474.step1.return.json (changed lines end with //)</summary>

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
      "AccountNumber": "5568974959288217",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "32042013049835028110",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "9240727BE39E9369B57C368FA5C47539BE45",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "384741",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601229C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26084C509A2D5D99316C9F2701809F3303E0F0C89F34035E03029F3501229F36025D8C9F3704F9944B209F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-038474.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "48WBC5XG",
      "SoftwareVersion": "LRAUAUZS",
      "FirmwareVersion": "DW77IQXV",
      "SequenceNumber": "384742",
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

<details open><summary>Test data - expected, step 2: TD-TC-038474.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "48WBC5XG",
      "SoftwareVersion": "LRAUAUZS",
      "FirmwareVersion": "DW77IQXV",
      "SequenceNumber": "384742",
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

1. **Other negative tests that break a second rule besides the one under test** - open [TC-038137](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L3) and read the test name and objective, then open [TD-TC-038137.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode`: actual `0011`; expected: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.
2. **Totals Request does not match the transactions of the flow** - open [TC-038272](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L132) and read the test name and objective, then open [TD-TC-038272.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step3.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Count 00001, amount 00001500, grand total 00001500
3. **Negative tests whose premise is not in ATL105 - the expected decline is not justified** - open [TC-038285](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L144) and read the test name and objective, then open test case record [test_cases.jsonl line 144](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L144) → `test_objective`: actual `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Shazam Debit card (transaction not supported) -> declined`; expected Response Code `1`; expected: Remove or rewrite the test around a rule ATL105 states.
4. **The Terminal Identifier is a generated placeholder, yet the test cases are marked ready** - open [TC-038137](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L3) and read the test name and objective, then open [TD-TC-038137.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step1.purchase.json#L9), [TD-TC-038137.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821001`; expected: Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
5. **Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)** - open [TC-038272](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L132) and read the test name and objective, then open [TD-TC-038272.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode`: actual `3011`; expected: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '011' = see Appendix E.
6. **'Different terminal' negative tests use a terminal BUYPASS does not know** - open [TC-038594](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L405) and read the test name and objective, then open [TD-TC-038594.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038594.json) → `Standard Message Data Segment → TerminalIdentifier`: actual `None`; expected: Use a second real terminal of the same merchant.
7. **EMV chip data is generated, not captured from a card or simulator** - open [TC-038137](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L3) and read the test name and objective, then open [TD-TC-038137.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum`: actual `2012091700000100000102171`; expected: Confirm the checksum of the host's current CA Public Key file before execution.
8. **Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)** - open [TC-038137](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L3) and read the test name and objective, then open [TD-TC-038137.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber`: actual `5562294310901218`; expected: Client to supply the value; recalculate the segment length when it is filled in.
9. **Other points to confirm** - open [TC-038272](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L132) and read the test name and objective, then open TD-TC-038272.step2.completion.json: actual `(absent)`; expected: Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130.
10. **Totals Request device versions are generated placeholders** - open [TC-038272](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L132) and read the test name and objective, then open [TD-TC-038272.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step3.totals.json#L5) → `Totals Data Segment`: actual `ZWZQ668P, 3156JSH8, USSA4L6M`; expected: Use the versions of the certified device that runs the test.
11. **Totals: Authorization Only (AO) bucket after the flow** - open [TC-038272](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L132) and read the test name and objective, then open [TD-TC-038272.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step3.totals.json#L5) → `Totals Data Segment`: actual `DB  `; expected: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
12. **Expected Response Code not stated for a step, or several codes accepted** - open [TC-038135](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L1) and read the test name and objective, then open test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)`: actual `expected_response.response_code (step 2)` = `null`; expected: State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
13. **Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts** - open [TC-038474](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L304) and read the test name and objective, then open [TD-TC-038474.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step2.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
14. **ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context** - open [TC-038590](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L401) and read the test name and objective, then open test case record [test_cases.jsonl line 401](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl#L401) → `spec_basis[1]`: actual `spec_basis[1]` = `p.363: "Account Number: ANS max 24"`; expected: Quote the text exactly as it appears on the page.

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
Run key `shazam_debit:main:20261130-171346-9df99d` - 18 result(s) recorded by the AI / SME review between 2026-11-30T18:10 and 2026-11-30T18:24: COMPLIANT 5 · NEEDS_SME 5 · REJECTED 5 · CONFIRMED 3. Every rule id and quote was checked against the ATL105 v2026-5 compendium when it was recorded (`add-finding` refuses anything else); corrected results are replaced by their correction.

| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | Rationale | By |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `6a2469fe` | **COMPLIANT** | TC-038135 | NONE | Segment 111 -> Table 082 | `Table 082 (absent)` | Table 082 on Incremental Authorization transaction types | CODE-RULE-063 | high | Worklist main A1: Opened TD-TC-038135.step1.purchase.json, TD-TC-038135.step2.reversal.json and its sidecar. The test case is a Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier (BR64_TS1_TC3), not an Incremental Authorization s | copilot |
| 2 | `a3e17339` | **COMPLIANT** | TC-038135 | NONE | Segments 102/111 -> non-fuel product measurement | `No Segment 102 or Table 078` | Apply when non-fuel product data is carried | ELEM-B-RULE-140 | high | Worklist main A2: Opened TD-TC-038135.step1.purchase.json, TD-TC-038135.step2.reversal.json and its sidecar. The request has no product-code segment or Table 078; compliance is limited to the absence of this conditional payload - no fleet product payload was validated. | copilot |
| 3 | `ab5f4f81` | **COMPLIANT** | TC-038142 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 9381` | Table 082 with a 4-character Terminal Transaction Number | VARINFO-RULE-195 | high | Worklist main A3: Opened TD-TC-038142.json and its sidecar. The 'Decision table: Purchase/Capture with incremental = original' (BR64_TS1_TC10) request sends Table 082 with length 004 (9381, an awaited client value). The mandate is for Discover only; the Shazam Debit request carries the table in the  | copilot |
| 4 | `e7511ea1` | **NEEDS_SME** | TC-038142 | NONE | Segment 111 -> Table 082 | `9381; awaiting_client_value` | Unique TTN per open original IA; retained across its series | VARINFO-RULE-196 | medium | Worklist main A4: Opened TD-TC-038142.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. | copilot |
| 5 | `78a1ee3b` | **COMPLIANT** | TC-038142 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 9381` | Table 082 may be sent; the optionality statement covers Visa / MasterCard / Amex | VARINFO-RULE-197 | high | Worklist main A5: Opened TD-TC-038142.json and its sidecar. The rule makes Table 082 optional for Visa, MasterCard and Amex; the Shazam Debit request sends it anyway, so its presence cannot break the rule. | copilot |
| 6 | `29af0e57` | **COMPLIANT** | TC-038286 | NONE | Segment 111 -> Table 032 | `08001I` | Do not send or interpret sub-table 11 as a refund authorization indicator | VARINFO-RULE-167 | high | Worklist main A6: Opened TD-TC-038286.json and its sidecar; Table 032 carries sub-table(s) 08, not the reserved sub-table 11. | copilot |
| 7 | `c17685e4` | **REJECTED** | TC-038137 | D-09 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0011 (card type 011)` | An Appendix E-2b financial card type of the debit card family (011 is listed as '011 Debit checking Debit'); not 020 Credit | - | high | Worklist main C1: Opened TD-TC-038137.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Shazam Debit test and Appendix E-2b lists 011 as a financial Prompt Code card type of the debit card family; the 'not 020' finding is a framework false positive for | copilot |
| 8 | `410b324f` | **CONFIRMED** | TC-038272 | D-01 (TOTALS_FLOW_MISMATCH) | Step 3 Segment 105 -> totals | `DB count 00001, amount 00000000, grand total 00000000` | count 00001, amount 00001500, grand total 00001500 for this flow | CODE-RULE-052 | high | Worklist main C2: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, bu | copilot |
| 9 | `964cb53f` | **REJECTED** | TC-038285 | C-02 (X_NEG_PREMISE) | Test objective (negative premise) | `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Shazam Debit card (transaction not supported) -> declin` | Keep the negative test: Mail/Phone Reversal is not a supported debit card transaction | - | high | Worklist main C3: Opened TD-TC-038285.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of Shazam Debit: the debit card list of supported transactions does not include Mail/Phone Reversal, so the negative premise is grounded. | copilot |
| 10 | `9066ad7a` | **REJECTED** | TC-038135 | D-11 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0011 (card type 011)` | An Appendix E-2b financial card type of the debit card family (011 is listed as '011 Debit checking Debit'); not 020 Credit | - | high | Worklist main C4: Opened TD-TC-038135.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a Shazam Debit test and Appendix E-2b lists 011 as a financial Prompt Code card type of the debit card family; the 'not 020' finding is a framework false positive for | copilot |
| 11 | `61df9d87` | **REJECTED** | TC-038594 | C-07 (X_NEG_RANDOM_TERMINAL) | Segment 100 -> TerminalIdentifier | `Segment 100 omitted; no TerminalIdentifier` | Do not infer a different generated terminal from an omitted segment | - | high | Worklist main C5: Opened TD-TC-038594.json. The negative objective (required segment 100 Standard Message Data Segment omitted) omits Segment 100; the finding's empty value comes from that design, not from an unregistered terminal. The recorded C-07 filter also treats the generated terminal as an en | copilot |
| 12 | `02bdefbc` | **NEEDS_SME** | TC-038135 | C-04 (EXPECTED_RESPONSE_OPEN) | Expected Response Code | `any of 0, 2` | An operation-specific Response Code oracle | - | medium | Worklist main C6: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-038135.step1.purchase. | copilot |
| 13 | `0dc15196` | **NEEDS_SME** | TC-038272 | S-05 (EMV_COMPLETION_NO_CHIP_DATA) | Step 2 -> Segment 130 | `(absent)` | BUYPASS-confirmed chip-data requirements for this EMV completion | - | medium | Worklist main C7: Opened the original EMV request, the completion and their sidecars. The completion carries no chip-data segment; the worklist supplies no compendium basis that decides this completion-specific requirement. Files opened: TD-TC-038272.step1.auth-only.json, TD-TC-038272.step2.completi | copilot |
| 14 | `f01897e8` | **NEEDS_SME** | TC-038272 | S-02 (TOTALS_AO_BUCKET) | Segment 105 -> AO bucket | `DB  ` | Clarify the AO bucket treatment after the flow | CODE-RULE-053 | medium | Worklist main C8: Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-038272.step1.aut | copilot |
| 15 | `bcc80e83` | **NEEDS_SME** | TC-038474 | S-06 (TOTALS_NEGATIVE_NET) | Segment 105 -> totals | `count 00001, amount 00000000, grand total 00000000` | BUYPASS-confirmed encoding of a negative amount after the return | CODE-RULE-052 | medium | Worklist main C9: Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-038474.step1.return.json, TD-TC-038474.step2.totals.json. | copilot |
| 16 | `d1c44465` | **CONFIRMED** | TC-038135 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5560874104763940` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E1: Opened TD-TC-038135.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not  | copilot |
| 17 | `64e1b470` | **CONFIRMED** | TC-038137 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5562294310901218` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E2: Opened TD-TC-038137.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not  | copilot |
| 18 | `ed91dfe5` | **REJECTED** | TC-038151 | D-11 (FIELD_105_13) | Step 2 Segment 105 -> CardLabel | `'DB'` | 'DB' (Section 9.2 category of this flow), as sent | - | high | Additional review of easy-read card P6 (FIELD_105_13, not in the worklist): opened TD-TC-038151.step1.purchase.json, TD-TC-038151.step2.totals.json. The totals request (line 20) uses the 'DB' category and debit card transactions, which Section 9.2 groups under 'DB'. The validator expects the CC buck | copilot |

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
| [test_cases/test_cases.jsonl](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_cases/test_cases.jsonl) | `631645d616970f2d…` | yes |
| [test_data/TD-TC-038137.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step1.purchase.json) | `231297fc2ba1fb28…` | yes |
| [test_data/TD-TC-038137.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038137.step2.reversal.json) | `01d39d27a554c9fc…` | yes |
| [test_data/TD-TC-038590.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038590.json) | `81155034117f9abc…` | yes |
| [test_data/TD-TC-038272.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step1.auth-only.json) | `f9b907e7ffae0dc8…` | yes |
| [test_data/TD-TC-038272.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step2.completion.json) | `9f1c4d91086312f2…` | yes |
| [test_data/TD-TC-038272.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038272.step3.totals.json) | `926d7ad13df9d45f…` | yes |
| [test_data/TD-TC-038318.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step1.auth-only.json) | `3b86e597b254853e…` | yes |
| [test_data/TD-TC-038318.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step2.completion.json) | `fbd613df4ad84e3c…` | yes |
| [test_data/TD-TC-038318.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038318.step3.totals.json) | `40914979dde7b57f…` | yes |
| [test_data/TD-TC-038285.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038285.json) | `fd2990a44250db7b…` | yes |
| [test_data/TD-TC-038135.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step1.purchase.json) | `5ef0b9165011cdc6…` | yes |
| [test_data/TD-TC-038135.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038135.step2.reversal.json) | `db40ed04234562eb…` | yes |
| [test_data/TD-TC-038151.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038151.step1.purchase.json) | `0d6a425607c737c6…` | yes |
| [test_data/TD-TC-038151.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038151.step2.totals.json) | `c6fc9efb1295fb07…` | yes |
| [test_data/TD-TC-038594.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038594.json) | `16ac9a8ad664b296…` | yes |
| [test_data/TD-TC-038474.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step1.return.json) | `15d8bc28f184eac5…` | yes |
| [test_data/TD-TC-038474.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/shazam_debit/test_data/TD-TC-038474.step2.totals.json) | `bcd9f6b96b7c223b…` | yes |

The other 697 test data files of the run were read as well, for the checks across test cases (Sequence Number per terminal, identical requests).

| Document | What it is |
|---|---|
| [Result_MD_Folder/ATL105-TD-Validation-Summary.md](Result_MD_Folder/ATL105-TD-Validation-Summary.md) | Summary: every finding with the ATL105 section, PDF page, printed page and exact text, how to check it by hand and the fix |
| [Result_MD_Folder/TC-038137.md](Result_MD_Folder/TC-038137.md) | BR64_TS1_TC5: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-038590.md](Result_MD_Folder/TC-038590.md) | BR64_TS20_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-038272.md](Result_MD_Folder/TC-038272.md) | BR64_TS7_TC34: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-038318.md](Result_MD_Folder/TC-038318.md) | BR64_TS8_TC32: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-038285.md](Result_MD_Folder/TC-038285.md) | BR64_TS7_TC46: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-038135.md](Result_MD_Folder/TC-038135.md) | BR64_TS1_TC3: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-038151.md](Result_MD_Folder/TC-038151.md) | BR64_TS1_TC19: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-038594.md](Result_MD_Folder/TC-038594.md) | BR64_TS2_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-038474.md](Result_MD_Folder/TC-038474.md) | BR64_TS13_TC9: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Manual Validation/TC-038137-Manual-Validation.md](Manual%20Validation/TC-038137-Manual-Validation.md) | BR64_TS1_TC5: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-038590-Manual-Validation.md](Manual%20Validation/TC-038590-Manual-Validation.md) | BR64_TS20_TC1: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-038285-Manual-Validation.md](Manual%20Validation/TC-038285-Manual-Validation.md) | BR64_TS7_TC46: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-038135-Manual-Validation.md](Manual%20Validation/TC-038135-Manual-Validation.md) | BR64_TS1_TC3: step-by-step manual validation guide with the ATL105 extracts |

Produced with (from `core-auth-ai-validation-framework/regression-artifact-validator`): `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\shazam_debit --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\shazam_debit" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc`. The validator ran on all 412 test cases of the run; this sheet covers the test cases above.

