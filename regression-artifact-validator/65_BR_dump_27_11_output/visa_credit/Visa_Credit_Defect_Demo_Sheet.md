# Visa Credit run 65BR-27-11: defect demo sheet for the BA review

> <!-- ATL105-KB:EASY-READ --> **Easier to read:** [Visa_Credit_Defect_Sheet_Easy_Read.md](Visa_Credit_Defect_Sheet_Easy_Read.md) lists only the defects, each with one example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 2026-3 PDF page to check it by hand. This sheet keeps the full technical detail.

## Purpose and scope

This sheet validates the AI-generated run `visa_credit` (main run, 844 test cases) with the ATL105 validator and the ATL105 v2026-5 knowledge base. It shows what changed since the previous recorded run, every defect the validator finds with all affected test cases, and the actual and expected test data of representative test cases. Every finding was produced by the ATL105 validator from the test case definitions and their test data files, every ATL105 text quoted here was found word for word on its PDF page, and every compendium rule cited was checked against the knowledge base.

| Item | Value |
|---|---|
| Run | [visa_credit](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/) - MasterCard Credit run of 27 Nov 2026, build `atl105-full-generated-ab40abe673` (only this run was used; its files were checked against the run's own MANIFEST.json - see the appendix) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf` |
| Test cases | [TC-012481](#tc-012481), [TC-012742](#tc-012742), [TC-013343](#tc-013343), [TC-013344](#tc-013344), [TC-012860](#tc-012860), [TC-012883](#tc-012883), [TC-012465](#tc-012465), [TC-012727](#tc-012727), [TC-012861](#tc-012861), [TC-013339](#tc-013339), [TC-013013](#tc-013013), [TC-012487](#tc-012487), [TC-013057](#tc-013057) |
| AI result | FAIL 12 · REVIEW 1 |
| Readiness | 7 `needs_client_input`, 5 `requires_review`, 1 `ready` |

- **TC** = test case: what the test says it will exercise (`test_cases.jsonl`, one test case per line).
- **TD** = test data: the request prepared for transmission to the host (`test_data/TD-TC-....json`).
- **DS** = data segment (Segment 100, 111, ...); **on the wire** = actually included in the transmitted request.
- **Element** = ATL105 data element (Chapter 13); **Table** = Variable Information table in Segment 111 (Appendix I).
- **FAIL** = must be fixed; **BLOCKED** = cannot run until a client or run-time value is supplied; **REVIEW** = to correct or to confirm with BUYPASS.

These are composition defects in the delivered test cases and test data, found by reading them against ATL105 - not observed production failures. No host transactions were executed for this review.

## What changed since the 27-11 run

The same validator (same ATL105 rules) was run on the 27-11 run (`mastercard_Credit_27_11_24`, 839 test cases, 1,440 test data files: FAIL 34 · BLOCKED 804 · REVIEW 1) and on this run (844 test cases, 1,437 test data files: FAIL 843 · REVIEW 1), so the counts below can be compared. Both runs are recorded in the ATL105 knowledge base (run keys `mastercard_Credit_27_11_24:main:20261127-171107-62a3bc` and `visa_credit:main:20261130-165656-52a756`). A regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.

### Defects the BA logged in earlier runs

| Logged defect | Defect id | What this run does | Status |
|---|---|---|---|
| BA review 19-11-2026 (GST) - Tax Type 1 = GST claimed but not sent (logged on the 16-11 run; still open in the 20-11 run, now on Purchase/Capture) | C-10 | no C-10 for 'Tax Type 1 = GST' in this run | **Not found in this run** - confirm it is fixed |
| BA review 16/19-11-2026 (Table 048 not sent, AI-team register N17-01) - Table 048 MasterCard Authentication Data claimed but not sent; fixed in the 20-11 run (now sent) | C-10 | no C-10 for 'Table 048' in this run | **Not found in this run** - confirm it is fixed |
| BA review 16/19-11-2026 (Table 048) - now sent, scope to confirm - Table 048 is now sent, but on POS purchases; ATL105 applies it to e-commerce 3-D Secure - confirm with BUYPASS | C-12 | no C-12 in this run | **Not found in this run** - confirm it is fixed |
| BA review 19-11-2026 (AVS Table 003 missing) - AVS information expected but no Table 003 sent; fixed in the 20-11 run (Table 003 waits for the client's AVS card data) | C-11 | no C-11 in this run | **Not found in this run** - confirm it is fixed |
| AI-team register N17-03 (Approval Number on an original Authorization Only) - Approval Number sent on an original Authorization Only; fixed in the 20-11 run | D-02 | no D-02 in this run | **Not found in this run** - confirm it is fixed |
| BA review 19-11-2026 (Segment 108) - Negative test premise not in ATL105 (Segment 108 left out although not required, TC-038607); that test is gone in 20-11, the defect type remains | C-02 | no C-02 in this run | **Not found in this run** - confirm it is fixed |
| BA review 19-11-2026 (AVS Table 003 missing) - fixed: Table 003 now waits for client data - AVS tests now carry Table 003 in Segment 111 with the client's AVS data still to supply; the tests are correctly not ready | I-03 | no I-03 for 'Table 003' in this run | **Not found in this run** - confirm it is fixed |

### Every defect kind - 27-11 run against this run (test cases with the finding)

| Id | Defect | Kind | 27-11 (839 TCs) | this run (844 TCs) | Change |
|---|---|---|---:|---:|---|
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | Test data defect | 28 | 28 | same |
| D-09 | A negative test breaks more than the one rule it is meant to break | Test data defect | 3 | 267 | more |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | Test data defect | 11 | 576 | more |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | Test data defect | 4 | 2 | fewer |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | Test case issue to correct | 299 | 297 | fewer |
| Q-02 | Quote is on a different page than cited | Citation issue | 1 | 0 | **fixed** |
| Q-03 | Quote is not word-for-word | Citation issue | 44 | 43 | fewer |
| Q-04 | Citation or device checkpoint from an unrelated section or document | Citation issue | 51 | 51 | same |
| I-01 | Terminal Identifier is a generated placeholder | Awaiting client input / run-time value | 838 | 843 | more |
| I-04 | EMV chip data is generated, not from a card / simulator | Awaiting client input / run-time value | 243 | 241 | fewer |
| I-05 | Totals Request device versions are generated placeholders | Awaiting client input / run-time value | 74 | 74 | same |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | Awaiting client input / run-time value | 102 | 106 | more |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | To confirm with BUYPASS / SME | 49 | 49 | same |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | To confirm with BUYPASS / SME | 95 | 100 | more |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | To confirm with BUYPASS / SME | 10 | 10 | same |
| S-05 | Other points to confirm | To confirm with BUYPASS / SME | 86 | 86 | same |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | To confirm with BUYPASS / SME | 8 | 8 | same |

New in this run: none. Gone: Q-02.

### Declared stand-in values

This run declares its run-time links and client values in `test_data_meta/<file>.meta.json` (`valueSubstitutions`), as its DELIVERY_CONTRACT.md describes: the test data carries a format-valid stand-in and the sidecar names what replaces it. 223 findings of checks that only compare the declared stand-in with the test case's placeholder (or with the original step) are reported as I-11 (run-time link) or I-12 (client value) - awaiting values, not defects (decision recorded in the knowledge base); each keeps the validator's own text. 109 findings on declared fields are kept as they are, because their check (format, presence, structure or test design) does not depend on the substituted value. The AI review checks one example of each kind ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part E).

| Validator finding | Rule | Declared as | Reported as | Findings |
|---|---|---|---|---:|
| D-09 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 190 |
| D-06 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 33 |
| D-09 | `FIELD_2` | awaiting_client_value | D-09 (kept) | 96 |
| D-11 | `FIELD_2` | awaiting_client_value | D-11 (kept) | 13 |

## Defects in this sheet

**In the run** = test cases of the whole run (844) with the defect; **shown** = test cases of this sheet. Each defect section lists every affected test case of the run.

| Defect | In the run | Shown | Kind | Defect id | Priority |
|---|---:|---:|---|---|---|
| [1. Other negative tests that break a second rule besides the one under test](#d1) | 267 | 5 | Test data defect | D-09 (also in 27-11 (3 test cases)) | High |
| [2. Card read from the chip or stripe, but the card data is only an MMYY expiry](#d2) | 2 | 2 | Test data defect | D-13 (also in 27-11 (4 test cases)) | High |
| [3. Totals Request does not match the transactions of the flow](#d3) | 28 | 3 | Test data defect | D-01 (also in 27-11 (28 test cases)) | High |
| [4. The Terminal Identifier is a generated placeholder, yet the test cases are marked ready](#d4) | 843 | 12 | Awaiting client input / run-time value | I-01 (also in 27-11 (838 test cases)) | High |
| [5. Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)](#d5) | 576 | 7 | Test data defect | D-11 (also in 27-11 (11 test cases)) | High |
| [6. 'Different terminal' negative tests use a terminal BUYPASS does not know](#d6) | 49 | 1 | To confirm with BUYPASS / SME | C-07 (also in 27-11 (49 test cases)) | Medium |
| [7. Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed](#d7) | 10 | 1 | To confirm with BUYPASS / SME | S-05 (also in 27-11 (10 test cases)) | Medium |
| [8. EMV chip data is generated, not captured from a card or simulator](#d8) | 241 | 8 | Awaiting client input / run-time value | I-04 (also in 27-11 (243 test cases)) | Medium |
| [9. Expiry format for stored credentials (entry mode 10) not stated](#d9) | 100 | 2 | To confirm with BUYPASS / SME | S-01 (also in 27-11 (95 test cases)) | Medium |
| [10. Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)](#d10) | 106 | 2 | Awaiting client input / run-time value | I-12 (also in 27-11 (102 test cases)) | Medium |
| [11. Other points to confirm](#d11) | 76 | 2 | To confirm with BUYPASS / SME | S-05 (also in 27-11 (76 test cases)) | Medium |
| [12. Totals Request device versions are generated placeholders](#d12) | 74 | 4 | Awaiting client input / run-time value | I-05 (also in 27-11 (74 test cases)) | Medium |
| [13. Totals: Authorization Only (AO) bucket after the flow](#d13) | 10 | 2 | To confirm with BUYPASS / SME | S-02 (also in 27-11 (10 test cases)) | Medium |
| [14. Expected Response Code not stated for a step, or several codes accepted](#d14) | 297 | 2 | Test case issue to correct | C-04 (also in 27-11 (299 test cases)) | Medium |
| [15. Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts](#d15) | 8 | 1 | To confirm with BUYPASS / SME | S-06 (also in 27-11 (8 test cases)) | Medium |
| [16. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#d16) | 94 | 3 | Citation issue | Q-03 (also in 27-11 (95 test cases)) | Low |

<a id="d1"></a>

## Defect 1: Other negative tests that break a second rule besides the one under test

**Priority:** High · **Kind:** Test data defect · **Test cases:** 5 shown (267 in the run) · **Defect id:** D-09 (also in 27-11 (3 test cases))

<details><summary>All 267 test cases of the run with this defect (click to expand)</summary>

[TC-012481](#tc-012481), [TC-012482](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L18), [TC-012483](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L19), [TC-012484](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L20), [TC-012491](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L27), [TC-012492](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L28), [TC-012507](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L43), [TC-012526](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L62), [TC-012527](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L63), [TC-012528](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L64), [TC-012529](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L65), [TC-012537](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L73), [TC-012538](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L74), [TC-012551](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L87), [TC-012570](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L101), [TC-012571](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L102), [TC-012572](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L103), [TC-012573](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L104), [TC-012581](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L111), [TC-012582](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L112), [TC-012593](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L123), [TC-012595](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L125), [TC-012596](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L126), [TC-012597](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L127), [TC-012621](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L146), [TC-012622](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L147), [TC-012623](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L148), [TC-012624](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L149), [TC-012631](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L155), [TC-012632](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L156), [TC-012643](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L167), [TC-012660](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L179), [TC-012661](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L180), [TC-012662](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L181), [TC-012663](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L182), [TC-012671](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L188), [TC-012672](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L189), [TC-012683](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L200), [TC-012702](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L214), [TC-012703](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L215), [TC-012704](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L216), [TC-012705](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L217), [TC-012712](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L223), [TC-012713](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L224), [TC-012724](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L235), [TC-012742](#tc-012742), [TC-012743](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L249), [TC-012744](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L250), [TC-012745](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L251), [TC-012753](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L259), [TC-012754](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L260), [TC-012765](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L270), [TC-012788](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L287), [TC-012789](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L288), [TC-012790](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L289), [TC-012791](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L290), [TC-012798](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L296), [TC-012799](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L297), [TC-012810](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L308), [TC-012814](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L312), [TC-012815](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L313), [TC-012816](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L314), [TC-012817](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L315), [TC-012821](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L319), [TC-012822](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L320), [TC-012826](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L324), [TC-012828](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L326), [TC-012829](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L327), [TC-012830](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L328), [TC-012831](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L329), [TC-012835](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L333), [TC-012836](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L334), [TC-012840](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L338), [TC-012843](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L341), [TC-012844](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L342), [TC-012845](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L343), [TC-012846](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L344), [TC-012857](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L355), [TC-012863](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L361), [TC-012864](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L362), [TC-012866](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L364), [TC-012867](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L365), [TC-012868](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L366), [TC-012869](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L367), [TC-012880](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L378), [TC-012886](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L384), [TC-012887](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L385), [TC-012891](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L389), [TC-012892](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L390), [TC-012893](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L391), [TC-012894](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L392), [TC-012903](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L401), [TC-012908](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L406), [TC-012909](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L407), [TC-012911](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L409), [TC-012912](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L410), [TC-012913](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L411), [TC-012914](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L412), [TC-012923](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L421), [TC-012928](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L426), [TC-012929](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L427), [TC-012931](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L429), [TC-012932](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L430), [TC-012933](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L431), [TC-012934](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L432), [TC-012943](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L441), [TC-012948](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L446), [TC-012949](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L447), [TC-012951](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L449), [TC-012952](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L450), [TC-012953](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L451), [TC-012954](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L452), [TC-012963](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L461), [TC-012968](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L466), [TC-012969](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L467), [TC-012971](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L469), [TC-012972](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L470), [TC-012973](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L471), [TC-012974](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L472), [TC-012983](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L481), [TC-012988](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L486), [TC-012989](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L487), [TC-012991](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L489), [TC-012992](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L490), [TC-012993](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L491), [TC-012994](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L492), [TC-013003](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L501), [TC-013008](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L506), [TC-013009](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L507), [TC-013011](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L509), [TC-013012](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L510), [TC-013013](#tc-013013), [TC-013014](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L512), [TC-013017](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L515), [TC-013022](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L520), [TC-013023](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L521), [TC-013030](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L528), [TC-013031](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L529), [TC-013032](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L530), [TC-013033](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L531), [TC-013034](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L532), [TC-013035](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L533), [TC-013037](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L535), [TC-013038](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L536), [TC-013039](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L537), [TC-013040](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L538), [TC-013043](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L541), [TC-013048](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L546), [TC-013049](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L547), [TC-013052](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L550), [TC-013053](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L551), [TC-013055](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L553), [TC-013059](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L557), [TC-013061](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L559), [TC-013062](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L560), [TC-013064](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L562), [TC-013068](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L566), [TC-013070](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L568), [TC-013071](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L569), [TC-013073](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L571), [TC-013076](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L574), [TC-013079](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L577), [TC-013080](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L578), [TC-013082](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L580), [TC-013085](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L583), [TC-013087](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L585), [TC-013088](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L586), [TC-013090](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L588), [TC-013093](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L591), [TC-013095](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L593), [TC-013096](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L594), [TC-013098](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L596), [TC-013101](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L599), [TC-013103](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L601), [TC-013104](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L602), [TC-013106](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L604), [TC-013109](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L607), [TC-013111](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L609), [TC-013112](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L610), [TC-013114](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L612), [TC-013117](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L615), [TC-013121](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L619), [TC-013125](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L623), [TC-013128](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L626), [TC-013131](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L629), [TC-013134](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L632), [TC-013137](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L635), [TC-013140](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L638), [TC-013143](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L641), [TC-013145](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L643), [TC-013147](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L645), [TC-013149](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L647), [TC-013151](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L649), [TC-013153](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L651), [TC-013155](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L653), [TC-013157](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L655), [TC-013159](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L657), [TC-013161](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L659), [TC-013163](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L661), [TC-013165](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L663), [TC-013167](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L665), [TC-013169](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L667), [TC-013171](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L669), [TC-013173](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L671), [TC-013175](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L673), [TC-013177](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L675), [TC-013179](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L677), [TC-013181](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L679), [TC-013182](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L680), [TC-013184](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L682), [TC-013185](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L683), [TC-013187](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L685), [TC-013188](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L686), [TC-013190](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L688), [TC-013191](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L689), [TC-013193](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L691), [TC-013194](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L692), [TC-013196](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L694), [TC-013198](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L696), [TC-013200](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L698), [TC-013202](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L700), [TC-013204](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L702), [TC-013206](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L704), [TC-013208](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L706), [TC-013218](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L716), [TC-013219](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L717), [TC-013221](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L719), [TC-013224](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L722), [TC-013225](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L723), [TC-013227](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L725), [TC-013230](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L728), [TC-013231](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L729), [TC-013232](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L730), [TC-013235](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L733), [TC-013236](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L734), [TC-013237](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L735), [TC-013240](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L738), [TC-013241](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L739), [TC-013242](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L740), [TC-013253](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L751), [TC-013254](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L752), [TC-013265](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L763), [TC-013266](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L764), [TC-013277](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L775), [TC-013278](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L776), [TC-013287](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L785), [TC-013288](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L786), [TC-013297](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L795), [TC-013298](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L796), [TC-013302](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L800) and 17 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-012481](#tc-012481) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L17)) | `needs_client_input` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-012481.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012481.step1.purchase.json), [TD-TC-012481.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012481.step2.reversal.json) |
| [TC-012742](#tc-012742) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L248)) | `needs_client_input` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-012742.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012742.step1.purchase.json), [TD-TC-012742.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012742.step2.reversal.json) |
| [TC-013343](#tc-013343) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L840)) | `needs_client_input` | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined | Required field Prompt Code omitted | [TD-TC-013343.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013343.json) |
| [TC-013344](#tc-013344) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L841)) | `needs_client_input` | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only Required field Prompt Code sent empty → declined | Required field Prompt Code sent empty | [TD-TC-013344.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013344.json) |
| [TC-013013](#tc-013013) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L511)) | `requires_review` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm) | Single rule broken: Mail/Phone Authorization Only -> Mail/Phone Purchase with Sequence Number not matching the original -> declined | [TD-TC-013013.step1.moto-auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013013.step1.moto-auth-only.json), [TD-TC-013013.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013013.step2.completion.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-012481 | 1 | [TD-TC-012481.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012481.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `4097646178495327` | Account Number is not valid |
| TC-012481 | 2 | [TD-TC-012481.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012481.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `4097646178495327` | Account Number is not valid |
| TC-012742 | 1 | [TD-TC-012742.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012742.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `4188448142601316` | Account Number is not valid |
| TC-012742 | 1 | [TD-TC-012742.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012742.step1.purchase.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-012742 | 2 | [TD-TC-012742.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012742.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `4188448142601316` | Account Number is not valid |
| TC-012742 | 2 | [TD-TC-012742.step2.reversal.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012742.step2.reversal.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-013343 | 1 | [TD-TC-013343.json line 11](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013343.json#L11) → `Standard Message Data Segment → AccountNumber` | `4503747657183513` | Account Number is not valid |
| TC-013343 | 1 | [TD-TC-013343.json line 35](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013343.json#L35) → `Variable Information Data Segment → VariableInformationSection[0]` | `021` | Table 005 value is not valid |
| TC-013344 | 1 | [TD-TC-013344.json line 11](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013344.json#L11) → `Standard Message Data Segment → AccountNumber` | `4222412468453395` | Account Number is not valid |
| TC-013013 | 1 | [TD-TC-013013.step1.moto-auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013013.step1.moto-auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `4033240518795229` | Account Number is not valid |
| TC-013013 | 2 | [TD-TC-013013.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013013.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | `4033240518795229` | Account Number is not valid |

### Expected behavior

- A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
- Add Table 056 sub-table 09 (MasterCard MIT/CIT category).
- 021

### Why this is a defect

- '4097646178495327' has BIN 409764, which is not in the MasterCard range.
- Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category).
- Note: test_data_meta/TD-TC-013343.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). '4503747657183513' has BIN 450374, which is not in the MasterCard range.
- '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90).

**BA explanation:** "A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told."

### Acceptance criteria

- Every field except the one under test is valid for the scenario; the other rule named in each finding is fixed.
- A regression check validates the whole request of each negative test except its deliberate field.

**Specification reference (ATL105, word for word):**

- Element 2 Account Number (Chapter 13), PDF p.364 (printed 13-24): "a variable length (up to 24 alphanumeric bytes) Account Number" ([ATL105 text line 21375](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21375))
- Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08, PDF p.575 (printed Appendix I-26): "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." ([ATL105 text line 30662](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30662))
- Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02, PDF p.589 (printed Appendix I-40): "This field is required for all subsequent Credential on File transactions." ([ATL105 text line 31460](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L31460))
- Section 10.13.2.4.2 Stored Credential Use Cases, PDF p.144 (printed 10-65): "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." ([ATL105 text line 6708](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L6708))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "10 Credential on file" ([ATL105 text line 34760](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34760))
- Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005), PDF p.555 (printed Appendix I-6): "Point-of-Service Entry Mode Information" ([ATL105 text line 29811](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29811))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "02 Magnetic stripe read with partial track data" ([ATL105 text line 34754](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34754))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.639 (printed Appendix J-2): "1 PIN entry capability (including both EMV Contact and Contactless)" ([ATL105 text line 34804](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34804))

**Test data excerpt - [TC-012481](#tc-012481), step 1, `TD-TC-012481.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 14
"AccountNumber": "4097646178495327",
// expected
"AccountNumber": "4097646178495327",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
```

<a id="d2"></a>

## Defect 2: Card read from the chip or stripe, but the card data is only an MMYY expiry

**Priority:** High · **Kind:** Test data defect · **Test cases:** 2 shown (2 in the run) · **Defect id:** D-13 (also in 27-11 (4 test cases))

<details><summary>All 2 test cases of the run with this defect (click to expand)</summary>

[TC-013343](#tc-013343), [TC-013344](#tc-013344)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-013343](#tc-013343) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L840)) | `needs_client_input` | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined | Required field Prompt Code omitted | [TD-TC-013343.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013343.json) |
| [TC-013344](#tc-013344) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L841)) | `needs_client_input` | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only Required field Prompt Code sent empty → declined | Required field Prompt Code sent empty | [TD-TC-013344.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013344.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-013343 | 1 | [TD-TC-013343.json line 12](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013343.json#L12) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0228` | Card Discretionary Block Data is not valid |
| TC-013344 | 1 | [TD-TC-013344.json line 12](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013344.json#L12) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1227` | Card Discretionary Block Data is not valid |

### Expected behavior

- `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.

### Why this is a defect

- '0228' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.

**BA explanation:** "Table 005 says the card was read (chip or magnetic stripe), so ATL105 expects the track data after the '=' (expiry YYMM, service code, discretionary data). The request sends only a 4-digit MMYY expiry, as for a keyed card - the message contradicts itself."

### Acceptance criteria

- A read card sends its Track 2 (equivalent) data after the '=' in Card Discretionary Block Data, or the test uses a keyed entry mode when only the expiry is known.

**Specification reference (ATL105, word for word):**

- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.371 (printed 13-31): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." ([ATL105 text line 21712](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21712))
- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.371 (printed 13-31): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ([ATL105 text line 21710](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21710))

**Test data excerpt - [TC-013343](#tc-013343), step 1, `TD-TC-013343.json` (selected fields, actual then expected):**

```jsonc
// actual - line 7
"SegmentLength": "070",
// expected
"SegmentLength": "070",  // D-13/I-01: recalculate: 053 + length of the track data + length of the real Terminal Identifier
// actual - line 12
"CardDiscretionaryBlockData": "0228",
// expected
"CardDiscretionaryBlockData": "<Track 2 data after '=': 2802 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 2802 (YYMM), service code, discretionary data - from the client's test card
```

<a id="d3"></a>

## Defect 3: Totals Request does not match the transactions of the flow

**Priority:** High · **Kind:** Test data defect · **Test cases:** 3 shown (28 in the run) · **Defect id:** D-01 (also in 27-11 (28 test cases))

<details><summary>All 28 test cases of the run with this defect (click to expand)</summary>

[TC-012860](#tc-012860), [TC-012861](#tc-012861), [TC-012883](#tc-012883), [TC-012884](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L382), [TC-012906](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L404), [TC-012907](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L405), [TC-012926](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L424), [TC-012927](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L425), [TC-012946](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L444), [TC-012947](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L445), [TC-012966](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L464), [TC-012967](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L465), [TC-012986](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L484), [TC-012987](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L485), [TC-013006](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L504), [TC-013007](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L505), [TC-013020](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L518), [TC-013021](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L519), [TC-013046](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L544), [TC-013047](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L545), [TC-013056](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L554), [TC-013065](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L563), [TC-013074](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L572), [TC-013083](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L581), [TC-013091](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L589), [TC-013099](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L597), [TC-013107](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L605), [TC-013115](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L613)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-012860](#tc-012860) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L358)) | `requires_review` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-012860.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step1.auth-only.json), [TD-TC-012860.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step2.completion.json), [TD-TC-012860.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step3.totals.json) |
| [TC-012883](#tc-012883) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L381)) | `requires_review` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-012883.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step1.auth-only.json), [TD-TC-012883.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step2.completion.json), [TD-TC-012883.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step3.totals.json) |
| [TC-012861](#tc-012861) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L359)) | `requires_review` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-012861.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012861.step1.auth-only.json), [TD-TC-012861.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012861.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-012860 | 3 | [TD-TC-012860.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-012883 | 3 | [TD-TC-012883.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-012861 | 2 | [TD-TC-012861.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012861.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00001500, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Count 00001, amount 00001500, grand total 00001500
- Leave out the AO bucket and send Grand Total 00000000

### Why this is a defect

- Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.
- Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total. The AO bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00001500.

**BA explanation:** "The totals at the end of the flow must add up the approved transactions of the same test (Section 9.2). The files send counts and amounts that do not match the steps, so a totals test cannot pass for the right reason."

### Acceptance criteria

- Card bucket count/amount and Grand Total are computed from the approved steps of the flow; an Authorization Only goes to the AO bucket; a bucket with net count 0 is not sent.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." ([ATL105 text line 3729](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3729))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total." ([ATL105 text line 3731](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3731))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" ([ATL105 text line 3719](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3719))
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))

**Test data excerpt - [TC-012860](#tc-012860), step 3, `TD-TC-012860.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d4"></a>

## Defect 4: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready

**Priority:** High · **Kind:** Awaiting client input / run-time value · **Test cases:** 12 shown (843 in the run) · **Defect id:** I-01 (also in 27-11 (838 test cases))

<details><summary>All 843 test cases of the run with this defect (click to expand)</summary>

[TC-012465](#tc-012465), [TC-012466](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L2), [TC-012467](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L3), [TC-012468](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L4), [TC-012469](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L5), [TC-012470](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L6), [TC-012471](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L7), [TC-012472](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L8), [TC-012473](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L9), [TC-012474](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L10), [TC-012475](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L11), [TC-012476](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L12), [TC-012477](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L13), [TC-012478](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L14), [TC-012479](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L15), [TC-012480](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L16), [TC-012481](#tc-012481), [TC-012482](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L18), [TC-012483](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L19), [TC-012484](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L20), [TC-012485](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L21), [TC-012486](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L22), [TC-012487](#tc-012487), [TC-012488](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L24), [TC-012489](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L25), [TC-012490](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L26), [TC-012491](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L27), [TC-012492](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L28), [TC-012493](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L29), [TC-012494](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L30), [TC-012495](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L31), [TC-012496](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L32), [TC-012497](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L33), [TC-012498](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L34), [TC-012499](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L35), [TC-012500](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L36), [TC-012501](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L37), [TC-012502](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L38), [TC-012503](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L39), [TC-012504](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L40), [TC-012505](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L41), [TC-012506](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L42), [TC-012507](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L43), [TC-012508](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L44), [TC-012509](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L45), [TC-012510](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L46), [TC-012511](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L47), [TC-012512](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L48), [TC-012513](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L49), [TC-012514](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L50), [TC-012515](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L51), [TC-012516](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L52), [TC-012517](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L53), [TC-012518](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L54), [TC-012519](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L55), [TC-012520](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L56), [TC-012521](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L57), [TC-012522](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L58), [TC-012523](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L59), [TC-012524](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L60), [TC-012525](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L61), [TC-012526](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L62), [TC-012527](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L63), [TC-012528](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L64), [TC-012529](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L65), [TC-012530](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L66), [TC-012531](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L67), [TC-012532](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L68), [TC-012533](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L69), [TC-012534](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L70), [TC-012535](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L71), [TC-012536](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L72), [TC-012537](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L73), [TC-012538](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L74), [TC-012539](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L75), [TC-012540](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L76), [TC-012541](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L77), [TC-012542](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L78), [TC-012543](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L79), [TC-012544](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L80), [TC-012545](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L81), [TC-012546](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L82), [TC-012547](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L83), [TC-012548](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L84), [TC-012549](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L85), [TC-012550](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L86), [TC-012551](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L87), [TC-012552](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L88), [TC-012553](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L89), [TC-012554](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L90), [TC-012555](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L91), [TC-012557](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L92), [TC-012558](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L93), [TC-012559](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L94), [TC-012560](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L95), [TC-012562](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L96), [TC-012563](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L97), [TC-012564](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L98), [TC-012565](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L99), [TC-012566](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L100), [TC-012570](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L101), [TC-012571](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L102), [TC-012572](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L103), [TC-012573](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L104), [TC-012575](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L105), [TC-012576](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L106), [TC-012577](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L107), [TC-012578](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L108), [TC-012579](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L109), [TC-012580](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L110), [TC-012581](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L111), [TC-012582](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L112), [TC-012583](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L113), [TC-012584](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L114), [TC-012585](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L115), [TC-012586](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L116), [TC-012587](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L117), [TC-012588](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L118), [TC-012589](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L119), [TC-012590](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L120), [TC-012591](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L121), [TC-012592](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L122), [TC-012593](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L123), [TC-012594](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L124), [TC-012595](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L125), [TC-012596](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L126), [TC-012597](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L127), [TC-012598](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L128), [TC-012599](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L129), [TC-012600](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L130), [TC-012601](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L131), [TC-012602](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L132), [TC-012603](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L133), [TC-012604](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L134), [TC-012605](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L135), [TC-012606](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L136), [TC-012608](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L137), [TC-012609](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L138), [TC-012610](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L139), [TC-012611](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L140), [TC-012613](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L141), [TC-012614](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L142), [TC-012615](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L143), [TC-012616](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L144), [TC-012617](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L145), [TC-012621](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L146), [TC-012622](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L147), [TC-012623](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L148), [TC-012624](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L149), [TC-012626](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L150), [TC-012627](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L151), [TC-012628](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L152), [TC-012629](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L153), [TC-012630](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L154), [TC-012631](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L155), [TC-012632](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L156), [TC-012633](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L157), [TC-012634](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L158), [TC-012635](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L159), [TC-012636](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L160), [TC-012637](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L161), [TC-012638](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L162), [TC-012639](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L163), [TC-012640](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L164), [TC-012641](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L165), [TC-012642](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L166), [TC-012643](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L167), [TC-012644](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L168), [TC-012645](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L169), [TC-012647](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L170), [TC-012648](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L171), [TC-012649](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L172), [TC-012650](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L173), [TC-012652](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L174), [TC-012653](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L175), [TC-012654](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L176), [TC-012655](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L177), [TC-012656](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L178), [TC-012660](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L179), [TC-012661](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L180), [TC-012662](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L181), [TC-012663](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L182), [TC-012665](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L183), [TC-012667](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L184), [TC-012668](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L185), [TC-012669](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L186), [TC-012670](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L187), [TC-012671](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L188), [TC-012672](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L189), [TC-012673](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L190), [TC-012674](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L191), [TC-012675](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L192), [TC-012676](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L193), [TC-012677](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L194), [TC-012678](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L195), [TC-012679](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L196), [TC-012680](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L197), [TC-012681](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L198), [TC-012682](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L199), [TC-012683](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L200), [TC-012684](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L201), [TC-012685](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L202), [TC-012686](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L203), [TC-012687](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L204), [TC-012689](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L205), [TC-012690](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L206), [TC-012691](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L207), [TC-012692](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L208), [TC-012694](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L209), [TC-012695](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L210), [TC-012696](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L211), [TC-012697](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L212), [TC-012698](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L213), [TC-012702](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L214), [TC-012703](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L215), [TC-012704](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L216), [TC-012705](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L217), [TC-012707](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L218), [TC-012708](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L219), [TC-012709](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L220), [TC-012710](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L221), [TC-012711](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L222), [TC-012712](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L223), [TC-012713](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L224), [TC-012714](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L225), [TC-012715](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L226), [TC-012716](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L227), [TC-012717](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L228), [TC-012718](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L229), [TC-012719](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L230), [TC-012720](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L231), [TC-012721](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L232), [TC-012722](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L233), [TC-012723](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L234), [TC-012724](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L235), [TC-012725](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L236), [TC-012726](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L237), [TC-012727](#tc-012727), [TC-012729](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L239), [TC-012730](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L240), [TC-012731](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L241), [TC-012732](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L242), [TC-012734](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L243), [TC-012735](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L244), [TC-012736](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L245), [TC-012737](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L246), [TC-012738](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L247), [TC-012742](#tc-012742), [TC-012743](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L249), [TC-012744](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L250) and 593 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-012481](#tc-012481) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L17)) | `needs_client_input` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-012481.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012481.step1.purchase.json), [TD-TC-012481.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012481.step2.reversal.json) |
| [TC-012742](#tc-012742) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L248)) | `needs_client_input` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-012742.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012742.step1.purchase.json), [TD-TC-012742.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012742.step2.reversal.json) |
| [TC-013343](#tc-013343) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L840)) | `needs_client_input` | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined | Required field Prompt Code omitted | [TD-TC-013343.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013343.json) |
| [TC-013344](#tc-013344) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L841)) | `needs_client_input` | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only Required field Prompt Code sent empty → declined | Required field Prompt Code sent empty | [TD-TC-013344.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013344.json) |
| [TC-012860](#tc-012860) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L358)) | `requires_review` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-012860.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step1.auth-only.json), [TD-TC-012860.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step2.completion.json), [TD-TC-012860.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step3.totals.json) |
| [TC-012883](#tc-012883) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L381)) | `requires_review` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-012883.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step1.auth-only.json), [TD-TC-012883.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step2.completion.json), [TD-TC-012883.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step3.totals.json) |
| [TC-012465](#tc-012465) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-012465.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012465.json) |
| [TC-012727](#tc-012727) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L238)) | `needs_client_input` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-012727.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012727.json) |
| [TC-012861](#tc-012861) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L359)) | `requires_review` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-012861.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012861.step1.auth-only.json), [TD-TC-012861.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012861.step2.totals.json) |
| [TC-013013](#tc-013013) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L511)) | `requires_review` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm) | Single rule broken: Mail/Phone Authorization Only -> Mail/Phone Purchase with Sequence Number not matching the original -> declined | [TD-TC-013013.step1.moto-auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013013.step1.moto-auth-only.json), [TD-TC-013013.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013013.step2.completion.json) |
| [TC-012487](#tc-012487) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L23)) | `needs_client_input` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved | Valid flow: Purchase/Capture -> Purchase Reversal | [TD-TC-012487.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012487.step1.purchase.json), [TD-TC-012487.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012487.step2.reversal.json) |
| [TC-013057](#tc-013057) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L555)) | `requires_review` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-013057.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013057.step1.return.json), [TD-TC-013057.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013057.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-012481 | - | [TD-TC-012481.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012481.step1.purchase.json#L9), [TD-TC-012481.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012481.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-012742 | - | [TD-TC-012742.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012742.step1.purchase.json#L9), [TD-TC-012742.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012742.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-013343 | - | [TD-TC-013343.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013343.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `VZ15598162001` | The Terminal Identifier is a placeholder |
| TC-013344 | - | [TD-TC-013344.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013344.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `VZ15598162001` | The Terminal Identifier is a placeholder |
| TC-012860 | - | [TD-TC-012860.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step1.auth-only.json#L9), [TD-TC-012860.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-012883 | - | [TD-TC-012883.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step1.auth-only.json#L9), [TD-TC-012883.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-012465 | - | [TD-TC-012465.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012465.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-012727 | - | [TD-TC-012727.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012727.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-012861 | - | [TD-TC-012861.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012861.step1.auth-only.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-013013 | - | [TD-TC-013013.step1.moto-auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013013.step1.moto-auth-only.json#L9), [TD-TC-013013.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013013.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-012487 | - | [TD-TC-012487.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012487.step1.purchase.json#L9), [TD-TC-012487.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012487.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-013057 | - | [TD-TC-013057.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013057.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |

### Expected behavior

- Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.

### Why it matters

- The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.
- The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'VZ15598162001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '15' = Hawaii (HI), United States.

**BA explanation:** "Every request uses a made-up terminal. BUYPASS only accepts terminals it has set up, so these tests cannot run until the real Terminal ID is supplied - and they should not be 'ready' until then."

### Acceptance criteria

- Client / BUYPASS supply the real Terminal Identifier of the merchant's terminal; every step uses it and the Segment 100 length is recalculated.
- A test case with a placeholder terminal has a status other than 'ready'.
- A regression check flags 'ready' test cases whose merchant is a placeholder.

**Specification reference (ATL105, word for word):**

- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "The Terminal Identifier must be assigned by and set up at BUYPASS." ([ATL105 text line 23795](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23795))
- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)." ([ATL105 text line 23816](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23816))
- Appendix D. Valid State Codes, PDF p.515 (printed Appendix D-2): "Oregon OR 41" ([ATL105 text line 28244](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L28244))
- Appendix D. Valid State Codes, PDF p.514 (printed Appendix D-1): "Hawaii HI 15" ([ATL105 text line 28203](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L28203))

**Test data excerpt - [TC-012481](#tc-012481), step 1, `TD-TC-012481.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 7
"SegmentLength": "083",
// expected
"SegmentLength": "083",  // I-01: recalculate: 070 + length of the real Terminal Identifier
// actual - line 9
"TerminalIdentifier": "JX41894821001",
// expected
"TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
```

<a id="d5"></a>

## Defect 5: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)

**Priority:** High · **Kind:** Test data defect · **Test cases:** 7 shown (576 in the run) · **Defect id:** D-11 (also in 27-11 (11 test cases))

<details><summary>All 576 test cases of the run with this defect (click to expand)</summary>

[TC-012465](#tc-012465), [TC-012466](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L2), [TC-012467](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L3), [TC-012468](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L4), [TC-012469](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L5), [TC-012470](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L6), [TC-012471](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L7), [TC-012472](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L8), [TC-012473](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L9), [TC-012474](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L10), [TC-012475](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L11), [TC-012476](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L12), [TC-012477](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L13), [TC-012478](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L14), [TC-012479](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L15), [TC-012480](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L16), [TC-012485](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L21), [TC-012486](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L22), [TC-012487](#tc-012487), [TC-012488](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L24), [TC-012489](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L25), [TC-012490](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L26), [TC-012493](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L29), [TC-012494](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L30), [TC-012495](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L31), [TC-012496](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L32), [TC-012497](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L33), [TC-012498](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L34), [TC-012499](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L35), [TC-012500](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L36), [TC-012501](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L37), [TC-012502](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L38), [TC-012503](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L39), [TC-012504](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L40), [TC-012505](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L41), [TC-012506](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L42), [TC-012508](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L44), [TC-012509](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L45), [TC-012510](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L46), [TC-012511](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L47), [TC-012512](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L48), [TC-012513](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L49), [TC-012514](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L50), [TC-012515](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L51), [TC-012516](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L52), [TC-012517](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L53), [TC-012518](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L54), [TC-012519](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L55), [TC-012520](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L56), [TC-012521](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L57), [TC-012522](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L58), [TC-012523](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L59), [TC-012524](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L60), [TC-012525](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L61), [TC-012530](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L66), [TC-012531](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L67), [TC-012532](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L68), [TC-012533](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L69), [TC-012534](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L70), [TC-012535](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L71), [TC-012536](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L72), [TC-012539](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L75), [TC-012540](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L76), [TC-012541](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L77), [TC-012542](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L78), [TC-012543](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L79), [TC-012544](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L80), [TC-012545](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L81), [TC-012546](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L82), [TC-012547](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L83), [TC-012548](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L84), [TC-012549](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L85), [TC-012550](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L86), [TC-012552](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L88), [TC-012553](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L89), [TC-012554](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L90), [TC-012555](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L91), [TC-012557](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L92), [TC-012558](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L93), [TC-012559](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L94), [TC-012560](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L95), [TC-012562](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L96), [TC-012563](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L97), [TC-012564](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L98), [TC-012565](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L99), [TC-012566](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L100), [TC-012575](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L105), [TC-012576](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L106), [TC-012577](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L107), [TC-012578](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L108), [TC-012579](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L109), [TC-012580](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L110), [TC-012583](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L113), [TC-012584](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L114), [TC-012585](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L115), [TC-012586](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L116), [TC-012587](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L117), [TC-012588](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L118), [TC-012589](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L119), [TC-012590](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L120), [TC-012591](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L121), [TC-012592](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L122), [TC-012594](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L124), [TC-012598](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L128), [TC-012599](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L129), [TC-012600](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L130), [TC-012601](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L131), [TC-012602](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L132), [TC-012603](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L133), [TC-012604](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L134), [TC-012605](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L135), [TC-012606](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L136), [TC-012608](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L137), [TC-012609](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L138), [TC-012610](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L139), [TC-012611](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L140), [TC-012613](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L141), [TC-012614](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L142), [TC-012615](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L143), [TC-012616](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L144), [TC-012617](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L145), [TC-012626](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L150), [TC-012627](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L151), [TC-012628](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L152), [TC-012629](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L153), [TC-012630](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L154), [TC-012633](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L157), [TC-012634](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L158), [TC-012635](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L159), [TC-012636](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L160), [TC-012637](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L161), [TC-012638](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L162), [TC-012639](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L163), [TC-012640](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L164), [TC-012641](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L165), [TC-012642](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L166), [TC-012644](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L168), [TC-012645](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L169), [TC-012647](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L170), [TC-012648](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L171), [TC-012649](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L172), [TC-012650](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L173), [TC-012652](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L174), [TC-012653](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L175), [TC-012654](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L176), [TC-012655](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L177), [TC-012656](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L178), [TC-012665](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L183), [TC-012667](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L184), [TC-012668](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L185), [TC-012669](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L186), [TC-012670](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L187), [TC-012673](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L190), [TC-012674](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L191), [TC-012675](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L192), [TC-012676](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L193), [TC-012677](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L194), [TC-012678](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L195), [TC-012679](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L196), [TC-012680](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L197), [TC-012681](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L198), [TC-012682](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L199), [TC-012684](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L201), [TC-012685](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L202), [TC-012686](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L203), [TC-012687](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L204), [TC-012689](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L205), [TC-012690](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L206), [TC-012691](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L207), [TC-012692](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L208), [TC-012694](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L209), [TC-012695](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L210), [TC-012696](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L211), [TC-012697](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L212), [TC-012698](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L213), [TC-012707](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L218), [TC-012708](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L219), [TC-012709](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L220), [TC-012710](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L221), [TC-012711](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L222), [TC-012714](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L225), [TC-012715](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L226), [TC-012716](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L227), [TC-012717](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L228), [TC-012718](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L229), [TC-012719](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L230), [TC-012720](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L231), [TC-012721](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L232), [TC-012722](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L233), [TC-012723](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L234), [TC-012725](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L236), [TC-012726](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L237), [TC-012727](#tc-012727), [TC-012729](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L239), [TC-012730](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L240), [TC-012731](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L241), [TC-012732](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L242), [TC-012734](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L243), [TC-012735](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L244), [TC-012736](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L245), [TC-012737](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L246), [TC-012738](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L247), [TC-012746](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L252), [TC-012747](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L253), [TC-012748](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L254), [TC-012749](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L255), [TC-012750](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L256), [TC-012751](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L257), [TC-012752](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L258), [TC-012755](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L261), [TC-012756](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L262), [TC-012757](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L263), [TC-012758](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L264), [TC-012759](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L265), [TC-012760](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L266), [TC-012761](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L267), [TC-012762](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L268), [TC-012763](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L269), [TC-012766](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L271), [TC-012767](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L272), [TC-012768](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L273), [TC-012769](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L274), [TC-012771](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L275), [TC-012772](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L276), [TC-012773](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L277), [TC-012775](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L278), [TC-012776](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L279), [TC-012777](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L280), [TC-012778](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L281), [TC-012780](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L282), [TC-012781](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L283), [TC-012782](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L284), [TC-012783](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L285), [TC-012784](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L286), [TC-012793](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L291), [TC-012794](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L292), [TC-012795](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L293), [TC-012796](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L294), [TC-012797](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L295), [TC-012800](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L298), [TC-012801](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L299), [TC-012802](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L300), [TC-012803](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L301), [TC-012804](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L302), [TC-012805](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L303), [TC-012806](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L304), [TC-012807](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L305), [TC-012808](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L306), [TC-012809](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L307), [TC-012811](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L309) and 326 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-012860](#tc-012860) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L358)) | `requires_review` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-012860.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step1.auth-only.json), [TD-TC-012860.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step2.completion.json), [TD-TC-012860.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step3.totals.json) |
| [TC-012883](#tc-012883) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L381)) | `requires_review` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-012883.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step1.auth-only.json), [TD-TC-012883.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step2.completion.json), [TD-TC-012883.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step3.totals.json) |
| [TC-012465](#tc-012465) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-012465.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012465.json) |
| [TC-012727](#tc-012727) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L238)) | `needs_client_input` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-012727.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012727.json) |
| [TC-012861](#tc-012861) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L359)) | `requires_review` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-012861.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012861.step1.auth-only.json), [TD-TC-012861.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012861.step2.totals.json) |
| [TC-012487](#tc-012487) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L23)) | `needs_client_input` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved | Valid flow: Purchase/Capture -> Purchase Reversal | [TD-TC-012487.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012487.step1.purchase.json), [TD-TC-012487.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012487.step2.reversal.json) |
| [TC-013057](#tc-013057) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L555)) | `requires_review` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-013057.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013057.step1.return.json), [TD-TC-013057.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013057.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-012860 | 1 | [TD-TC-012860.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `4832485946016689` | Account Number is not valid |
| TC-012860 | 2 | [TD-TC-012860.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | `4832485946016689` | Account Number is not valid |
| TC-012883 | 1 | [TD-TC-012883.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `4012189133251743` | Account Number is not valid |
| TC-012883 | 2 | [TD-TC-012883.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | `4012189133251743` | Account Number is not valid |
| TC-012465 | 1 | [TD-TC-012465.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012465.json#L14) → `Standard Message Data Segment → AccountNumber` | `4870813597449052` | Account Number is not valid |
| TC-012727 | 1 | [TD-TC-012727.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012727.json#L14) → `Standard Message Data Segment → AccountNumber` | `4049118607944712` | Account Number is not valid |
| TC-012727 | 1 | [TD-TC-012727.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012727.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-012861 | 1 | [TD-TC-012861.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012861.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `4489703749999356` | Account Number is not valid |
| TC-012861 | 2 | [TD-TC-012861.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012861.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `AO  ` | Card Label (Totals) is not valid |
| TC-012487 | 1 | [TD-TC-012487.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012487.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `4197534226763418` | Account Number is not valid |
| TC-012487 | 2 | [TD-TC-012487.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012487.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `4197534226763418` | Account Number is not valid |
| TC-013057 | 1 | [TD-TC-013057.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013057.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | `4634068812116161` | Account Number is not valid |

### Expected behavior

- A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
- Add Table 056 sub-table 09 (MasterCard MIT/CIT category).
- A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.

### Why this is a defect

- '4832485946016689' has BIN 483248, which is not in the MasterCard range.
- Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category).
- 'AO  ' is not the CC bucket of a MasterCard Credit card.

### Acceptance criteria

- Correct the value as stated in the finding.

**Specification reference (ATL105, word for word):**

- Element 2 Account Number (Chapter 13), PDF p.364 (printed 13-24): "a variable length (up to 24 alphanumeric bytes) Account Number" ([ATL105 text line 21375](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21375))
- Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08, PDF p.575 (printed Appendix I-26): "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." ([ATL105 text line 30662](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30662))
- Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02, PDF p.589 (printed Appendix I-40): "This field is required for all subsequent Credential on File transactions." ([ATL105 text line 31460](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L31460))
- Section 10.13.2.4.2 Stored Credential Use Cases, PDF p.144 (printed 10-65): "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." ([ATL105 text line 6708](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L6708))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "10 Credential on file" ([ATL105 text line 34760](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34760))
- Element 13 Card Label (Chapter 13), PDF p.372 (printed 13-32): "Fixed length of four alphanumeric characters; left-aligned and space-filled" ([ATL105 text line 21792](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21792))
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))

**Test data excerpt - [TC-012860](#tc-012860), step 1, `TD-TC-012860.step1.auth-only.json` (selected fields, actual then expected):**

```jsonc
// actual - line 14
"AccountNumber": "4832485946016689",
// expected
"AccountNumber": "4832485946016689",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
```

<a id="d6"></a>

## Defect 6: 'Different terminal' negative tests use a terminal BUYPASS does not know

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (49 in the run) · **Defect id:** C-07 (also in 27-11 (49 test cases))

<details><summary>All 49 test cases of the run with this defect (click to expand)</summary>

[TC-012482](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L18), [TC-012484](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L20), [TC-012527](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L63), [TC-012529](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L65), [TC-012571](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L102), [TC-012573](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L104), [TC-012622](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L147), [TC-012624](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L149), [TC-012661](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L180), [TC-012663](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L182), [TC-012703](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L215), [TC-012705](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L217), [TC-012743](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L249), [TC-012745](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L251), [TC-012789](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L288), [TC-012791](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L290), [TC-012815](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L313), [TC-012817](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L315), [TC-012829](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L327), [TC-012831](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L329), [TC-012844](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L342), [TC-012846](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L344), [TC-012867](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L365), [TC-012869](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L367), [TC-012892](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L390), [TC-012894](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L392), [TC-012912](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L410), [TC-012914](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L412), [TC-012932](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L430), [TC-012934](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L432), [TC-012952](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L450), [TC-012954](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L452), [TC-012972](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L470), [TC-012974](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L472), [TC-012992](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L490), [TC-012994](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L492), [TC-013012](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L510), [TC-013014](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L512), [TC-013038](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L536), [TC-013040](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L538), [TC-013053](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L551), [TC-013062](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L560), [TC-013071](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L569), [TC-013080](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L578), [TC-013088](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L586), [TC-013096](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L594), [TC-013104](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L602), [TC-013112](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L610), [TC-013339](#tc-013339)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-013339](#tc-013339) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L837)) | `ready` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry required Standard Message Data Segment omitted → declined | required segment 100 Standard Message Data Segment omitted | [TD-TC-013339.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013339.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-013339 | 1 | [TD-TC-013339.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013339.json) → `Standard Message Data Segment → TerminalIdentifier` | `None` | The 'different terminal' is a generated value not set up at BUYPASS |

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

## Defect 7: Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (10 in the run) · **Defect id:** S-05 (also in 27-11 (10 test cases))

<details><summary>All 10 test cases of the run with this defect (click to expand)</summary>

[TC-013013](#tc-013013), [TC-013014](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L512), [TC-013016](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L514), [TC-013020](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L518), [TC-013022](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L520), [TC-013039](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L537), [TC-013040](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L538), [TC-013042](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L540), [TC-013046](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L544), [TC-013048](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L546)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-013013](#tc-013013) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L511)) | `requires_review` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm) | Single rule broken: Mail/Phone Authorization Only -> Mail/Phone Purchase with Sequence Number not matching the original -> declined | [TD-TC-013013.step1.moto-auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013013.step1.moto-auth-only.json), [TD-TC-013013.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013013.step2.completion.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-013013 | 2 | [TD-TC-013013.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013013.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `6020` | Completion of a Mail/Phone Authorization Only: Transaction Type to confirm |

### Expected behavior

- Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0.

### Why it matters

- Step 2 completes the Mail/Phone Authorization Only (Transaction Type B) of step 1 with Prompt Code '6020' (Transaction Type 6 = Mail/Phone Purchase) and the Approval Number. Appendix G names a completion code only for POS (0 = point-of-sale purchase/preauthorized completion) and customer-activated (4) purchases; Element 5 says a Purchase Request carrying an Approval Number is preauthorized. ATL105 does not say which Transaction Type completes a Mail/Phone Authorization Only.

**BA explanation:** "The completion of a Mail/Phone Authorization Only is sent as a Mail/Phone Purchase (6) with the Approval Number. ATL105 names completion codes only for POS (0) and customer-activated (4) purchases, so BUYPASS must confirm the code before these tests can be trusted."

### Acceptance criteria

- BUYPASS confirms the Transaction Type that completes a Mail/Phone Authorization Only, and the tests use it.

**Specification reference (ATL105, word for word):**

- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ([ATL105 text line 29405](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29405))
- Element 5 Approval Number (Chapter 13), PDF p.368 (printed 13-28): "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ([ATL105 text line 21570](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21570))

**Test data excerpt - [TC-013013](#tc-013013), step 2, `TD-TC-013013.step2.completion.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // S-05: Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0.
```

<a id="d8"></a>

## Defect 8: EMV chip data is generated, not captured from a card or simulator

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 8 shown (241 in the run) · **Defect id:** I-04 (also in 27-11 (243 test cases))

<details><summary>All 241 test cases of the run with this defect (click to expand)</summary>

[TC-012465](#tc-012465), [TC-012466](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L2), [TC-012467](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L3), [TC-012468](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L4), [TC-012469](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L5), [TC-012470](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L6), [TC-012471](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L7), [TC-012472](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L8), [TC-012473](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L9), [TC-012474](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L10), [TC-012475](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L11), [TC-012476](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L12), [TC-012477](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L13), [TC-012478](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L14), [TC-012479](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L15), [TC-012480](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L16), [TC-012481](#tc-012481), [TC-012482](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L18), [TC-012483](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L19), [TC-012484](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L20), [TC-012485](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L21), [TC-012486](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L22), [TC-012487](#tc-012487), [TC-012488](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L24), [TC-012489](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L25), [TC-012490](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L26), [TC-012491](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L27), [TC-012492](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L28), [TC-012493](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L29), [TC-012494](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L30), [TC-012495](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L31), [TC-012496](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L32), [TC-012497](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L33), [TC-012498](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L34), [TC-012499](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L35), [TC-012500](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L36), [TC-012501](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L37), [TC-012502](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L38), [TC-012503](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L39), [TC-012504](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L40), [TC-012505](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L41), [TC-012506](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L42), [TC-012507](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L43), [TC-012508](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L44), [TC-012509](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L45), [TC-012510](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L46), [TC-012511](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L47), [TC-012512](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L48), [TC-012513](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L49), [TC-012514](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L50), [TC-012515](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L51), [TC-012516](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L52), [TC-012517](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L53), [TC-012518](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L54), [TC-012519](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L55), [TC-012520](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L56), [TC-012521](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L57), [TC-012522](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L58), [TC-012523](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L59), [TC-012524](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L60), [TC-012525](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L61), [TC-012526](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L62), [TC-012527](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L63), [TC-012528](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L64), [TC-012529](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L65), [TC-012530](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L66), [TC-012531](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L67), [TC-012532](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L68), [TC-012533](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L69), [TC-012534](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L70), [TC-012535](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L71), [TC-012536](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L72), [TC-012537](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L73), [TC-012538](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L74), [TC-012539](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L75), [TC-012540](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L76), [TC-012541](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L77), [TC-012542](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L78), [TC-012543](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L79), [TC-012544](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L80), [TC-012545](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L81), [TC-012546](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L82), [TC-012547](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L83), [TC-012548](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L84), [TC-012549](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L85), [TC-012550](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L86), [TC-012551](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L87), [TC-012552](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L88), [TC-012553](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L89), [TC-012842](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L340), [TC-012843](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L341), [TC-012844](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L342), [TC-012845](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L343), [TC-012846](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L344), [TC-012847](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L345), [TC-012848](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L346), [TC-012849](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L347), [TC-012850](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L348), [TC-012851](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L349), [TC-012852](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L350), [TC-012853](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L351), [TC-012854](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L352), [TC-012855](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L353), [TC-012856](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L354), [TC-012857](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L355), [TC-012858](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L356), [TC-012859](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L357), [TC-012860](#tc-012860), [TC-012861](#tc-012861), [TC-012862](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L360), [TC-012863](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L361), [TC-012864](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L362), [TC-012865](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L363), [TC-012866](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L364), [TC-012867](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L365), [TC-012868](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L366), [TC-012869](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L367), [TC-012870](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L368), [TC-012871](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L369), [TC-012872](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L370), [TC-012873](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L371), [TC-012874](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L372), [TC-012875](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L373), [TC-012876](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L374), [TC-012877](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L375), [TC-012878](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L376), [TC-012879](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L377), [TC-012880](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L378), [TC-012881](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L379), [TC-012882](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L380), [TC-012883](#tc-012883), [TC-012884](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L382), [TC-012885](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L383), [TC-012886](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L384), [TC-012887](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L385), [TC-013051](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L549), [TC-013052](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L550), [TC-013053](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L551), [TC-013054](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L552), [TC-013055](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L553), [TC-013056](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L554), [TC-013057](#tc-013057), [TC-013058](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L556), [TC-013059](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L557), [TC-013060](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L558), [TC-013061](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L559), [TC-013062](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L560), [TC-013063](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L561), [TC-013064](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L562), [TC-013065](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L563), [TC-013066](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L564), [TC-013067](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L565), [TC-013068](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L566), [TC-013118](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L616), [TC-013119](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L617), [TC-013120](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L618), [TC-013121](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L619), [TC-013122](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L620), [TC-013123](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L621), [TC-013124](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L622), [TC-013125](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L623), [TC-013144](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L642), [TC-013145](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L643), [TC-013146](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L644), [TC-013147](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L645), [TC-013158](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L656), [TC-013159](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L657), [TC-013160](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L658), [TC-013161](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L659), [TC-013172](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L670), [TC-013173](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L671), [TC-013174](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L672), [TC-013175](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L673), [TC-013176](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L674), [TC-013177](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L675), [TC-013178](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L676), [TC-013179](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L677), [TC-013195](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L693), [TC-013196](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L694), [TC-013197](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L695), [TC-013198](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L696), [TC-013209](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L707), [TC-013210](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L708), [TC-013216](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L714), [TC-013217](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L715), [TC-013218](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L716), [TC-013219](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L717), [TC-013220](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L718), [TC-013221](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L719), [TC-013222](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L720), [TC-013223](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L721), [TC-013224](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L722), [TC-013225](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L723), [TC-013226](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L724), [TC-013227](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L725), [TC-013243](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L741), [TC-013244](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L742), [TC-013245](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L743), [TC-013246](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L744), [TC-013247](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L745), [TC-013248](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L746), [TC-013249](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L747), [TC-013250](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L748), [TC-013251](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L749), [TC-013252](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L750), [TC-013253](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L751), [TC-013254](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L752), [TC-013255](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L753), [TC-013256](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L754), [TC-013257](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L755), [TC-013258](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L756), [TC-013259](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L757), [TC-013260](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L758), [TC-013261](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L759), [TC-013262](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L760), [TC-013263](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L761), [TC-013264](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L762), [TC-013265](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L763), [TC-013266](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L764), [TC-013299](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L797), [TC-013300](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L798), [TC-013301](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L799), [TC-013302](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L800), [TC-013303](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L801), [TC-013304](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L802), [TC-013305](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L803), [TC-013306](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L804), [TC-013307](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L805), [TC-013308](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L806), [TC-013309](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L807), [TC-013310](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L808), [TC-013323](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L821), [TC-013324](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L822), [TC-013330](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L828), [TC-013331](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L829), [TC-013338](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L836), [TC-013340](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L838), [TC-013342](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L839), [TC-013344](#tc-013344), [TC-013346](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L842), [TC-013348](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L844)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-012481](#tc-012481) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L17)) | `needs_client_input` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-012481.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012481.step1.purchase.json), [TD-TC-012481.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012481.step2.reversal.json) |
| [TC-013344](#tc-013344) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L841)) | `needs_client_input` | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only Required field Prompt Code sent empty → declined | Required field Prompt Code sent empty | [TD-TC-013344.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013344.json) |
| [TC-012860](#tc-012860) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L358)) | `requires_review` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-012860.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step1.auth-only.json), [TD-TC-012860.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step2.completion.json), [TD-TC-012860.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step3.totals.json) |
| [TC-012883](#tc-012883) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L381)) | `requires_review` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-012883.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step1.auth-only.json), [TD-TC-012883.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step2.completion.json), [TD-TC-012883.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step3.totals.json) |
| [TC-012465](#tc-012465) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-012465.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012465.json) |
| [TC-012861](#tc-012861) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L359)) | `requires_review` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-012861.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012861.step1.auth-only.json), [TD-TC-012861.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012861.step2.totals.json) |
| [TC-012487](#tc-012487) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L23)) | `needs_client_input` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved | Valid flow: Purchase/Capture -> Purchase Reversal | [TD-TC-012487.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012487.step1.purchase.json), [TD-TC-012487.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012487.step2.reversal.json) |
| [TC-013057](#tc-013057) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L555)) | `requires_review` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-013057.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013057.step1.return.json), [TD-TC-013057.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013057.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-012481 | - | [TD-TC-012481.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012481.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-012481 | - | [TD-TC-012481.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012481.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=5F8148CBAA9CFBD5, 9F36=AE8B, 9F37=E81A0566, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-013344 | - | [TD-TC-013344.json line 59](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013344.json#L59) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-013344 | - | [TD-TC-013344.json line 62](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013344.json#L62) → `EMV Request Data Segment → EMVChipData` | `9F26=FAC80503A3EB18D5, 9F36=46EC, 9F37=0E58495B, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-013344 | - | [TD-TC-013344.json line 62](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013344.json#L62) → `EMV Request Data Segment → EMVChipData` | `22 tags, CVM 9F34 = 5E0302` | Contactless chip data reuses the contact tag set |
| TC-012860 | - | [TD-TC-012860.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-012860 | - | [TD-TC-012860.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=B3D7056480B43468, 9F36=BE19, 9F37=71DD9862, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-012883 | - | [TD-TC-012883.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-012883 | - | [TD-TC-012883.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=C5E23E57EF94816A, 9F36=5D53, 9F37=AA93D5F6, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-012883 | - | [TD-TC-012883.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `22 tags, CVM 9F34 = 5E0302` | Contactless chip data reuses the contact tag set |
| TC-012465 | - | [TD-TC-012465.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012465.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-012465 | - | [TD-TC-012465.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012465.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=1C9B02047269952A, 9F36=87FE, 9F37=803AE9C2, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-012861 | - | [TD-TC-012861.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012861.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-012861 | - | [TD-TC-012861.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012861.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=319AD46351E50969, 9F36=4E46, 9F37=71E6C9E3, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-012487 | - | [TD-TC-012487.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012487.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-012487 | - | [TD-TC-012487.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012487.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=9417054B7508716E, 9F36=0666, 9F37=7E631AE4, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-013057 | - | [TD-TC-013057.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013057.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-013057 | - | [TD-TC-013057.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013057.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=37D0C87F97512432, 9F36=16EC, 9F37=D9799990, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |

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

<a id="d9"></a>

## Defect 9: Expiry format for stored credentials (entry mode 10) not stated

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 2 shown (100 in the run) · **Defect id:** S-01 (also in 27-11 (95 test cases))

<details><summary>All 100 test cases of the run with this defect (click to expand)</summary>

[TC-012727](#tc-012727), [TC-012729](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L239), [TC-012730](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L240), [TC-012731](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L241), [TC-012732](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L242), [TC-012734](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L243), [TC-012735](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L244), [TC-012736](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L245), [TC-012737](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L246), [TC-012738](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L247), [TC-012742](#tc-012742), [TC-012743](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L249), [TC-012744](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L250), [TC-012745](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L251), [TC-012746](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L252), [TC-012747](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L253), [TC-012748](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L254), [TC-012749](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L255), [TC-012750](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L256), [TC-012751](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L257), [TC-012752](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L258), [TC-012753](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L259), [TC-012754](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L260), [TC-012755](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L261), [TC-012756](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L262), [TC-012757](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L263), [TC-012758](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L264), [TC-012759](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L265), [TC-012760](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L266), [TC-012761](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L267), [TC-012762](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L268), [TC-012763](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L269), [TC-012765](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L270), [TC-012766](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L271), [TC-012767](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L272), [TC-012768](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L273), [TC-012769](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L274), [TC-012771](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L275), [TC-012772](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L276), [TC-012827](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L325), [TC-012828](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L326), [TC-012829](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L327), [TC-012830](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L328), [TC-012831](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L329), [TC-012832](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L330), [TC-012833](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L331), [TC-012834](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L332), [TC-012835](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L333), [TC-012836](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L334), [TC-012837](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L335), [TC-012838](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L336), [TC-012839](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L337), [TC-012840](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L338), [TC-012841](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L339), [TC-012970](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L468), [TC-012971](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L469), [TC-012972](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L470), [TC-012973](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L471), [TC-012974](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L472), [TC-012975](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L473), [TC-012976](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L474), [TC-012977](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L475), [TC-012978](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L476), [TC-012979](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L477), [TC-012980](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L478), [TC-012981](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L479), [TC-012982](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L480), [TC-012983](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L481), [TC-012984](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L482), [TC-012985](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L483), [TC-012986](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L484), [TC-012987](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L485), [TC-012988](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L486), [TC-012989](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L487), [TC-013036](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L534), [TC-013037](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L535), [TC-013038](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L536), [TC-013039](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L537), [TC-013040](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L538), [TC-013041](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L539), [TC-013042](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L540), [TC-013043](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L541), [TC-013044](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L542), [TC-013045](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L543), [TC-013046](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L544), [TC-013047](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L545), [TC-013048](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L546), [TC-013049](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L547), [TC-013050](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L548), [TC-013102](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L600), [TC-013103](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L601), [TC-013104](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L602), [TC-013105](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L603), [TC-013106](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L604), [TC-013107](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L605), [TC-013108](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L606), [TC-013109](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L607), [TC-013138](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L636), [TC-013139](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L637), [TC-013140](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L638)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-012742](#tc-012742) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L248)) | `needs_client_input` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-012742.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012742.step1.purchase.json), [TD-TC-012742.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012742.step2.reversal.json) |
| [TC-012727](#tc-012727) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L238)) | `needs_client_input` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-012727.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012727.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-012742 | - | Card Discretionary Block Data (entry mode 10 steps) | `0527` | Expiry format for stored credentials is not stated |
| TC-012727 | - | Card Discretionary Block Data (entry mode 10 steps) | `0730` | Expiry format for stored credentials is not stated |

### Expected behavior

- Confirm the expiry format for entry mode 10 with BUYPASS.

### Why it matters

- The stored-credential steps send the expiry as MMYY, the format for manually entered cards. ATL105 also says that card data the merchant stored is sent as Account Number = YYMM. Entry mode 10 uses stored credentials, and the spec does not say which of the two applies.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.372 (printed 13-32): "For a card whose number has been manually entered, the expiration date is in MMYY format" ([ATL105 text line 21761](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21761))
- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." ([ATL105 text line 4564](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4564))

<a id="d10"></a>

## Defect 10: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 2 shown (106 in the run) · **Defect id:** I-12 (also in 27-11 (102 test cases))

<details><summary>All 106 test cases of the run with this defect (click to expand)</summary>

[TC-012499](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L35), [TC-012507](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L43), [TC-012531](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L67), [TC-012551](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L87), [TC-012589](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L119), [TC-012593](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L123), [TC-012598](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L128), [TC-012599](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L129), [TC-012600](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L130), [TC-012601](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L131), [TC-012602](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L132), [TC-012603](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L133), [TC-012604](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L134), [TC-012639](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L163), [TC-012643](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L167), [TC-012679](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L196), [TC-012683](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L200), [TC-012720](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L231), [TC-012724](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L235), [TC-012765](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L270), [TC-012806](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L304), [TC-012810](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L308), [TC-012826](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L324), [TC-012840](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L338), [TC-012863](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L361), [TC-012864](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L362), [TC-012886](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L384), [TC-012887](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L385), [TC-012908](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L406), [TC-012909](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L407), [TC-012928](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L426), [TC-012929](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L427), [TC-012948](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L446), [TC-012949](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L447), [TC-012968](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L466), [TC-012969](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L467), [TC-012988](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L486), [TC-012989](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L487), [TC-013008](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L506), [TC-013009](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L507), [TC-013022](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L520), [TC-013023](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L521), [TC-013024](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L522), [TC-013025](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L523), [TC-013026](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L524), [TC-013027](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L525), [TC-013028](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L526), [TC-013029](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L527), [TC-013048](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L546), [TC-013049](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L547), [TC-013059](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L557), [TC-013068](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L566), [TC-013076](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L574), [TC-013085](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L583), [TC-013093](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L591), [TC-013101](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L599), [TC-013109](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L607), [TC-013117](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L615), [TC-013121](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L619), [TC-013125](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L623), [TC-013128](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L626), [TC-013131](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L629), [TC-013134](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L632), [TC-013137](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L635), [TC-013140](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L638), [TC-013143](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L641), [TC-013145](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L643), [TC-013147](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L645), [TC-013149](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L647), [TC-013151](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L649), [TC-013153](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L651), [TC-013155](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L653), [TC-013157](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L655), [TC-013159](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L657), [TC-013161](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L659), [TC-013163](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L661), [TC-013165](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L663), [TC-013167](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L665), [TC-013169](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L667), [TC-013171](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L669), [TC-013175](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L673), [TC-013179](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L677), [TC-013182](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L680), [TC-013185](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L683), [TC-013188](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L686), [TC-013191](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L689), [TC-013194](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L692), [TC-013196](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L694), [TC-013198](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L696), [TC-013200](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L698), [TC-013202](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L700), [TC-013204](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L702), [TC-013206](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L704), [TC-013208](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L706), [TC-013221](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L719), [TC-013227](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L725), [TC-013232](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L730), [TC-013237](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L735), [TC-013242](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L740), [TC-013254](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L752), [TC-013266](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L764), [TC-013278](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L776), [TC-013288](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L786), [TC-013298](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L796), [TC-013343](#tc-013343), [TC-013344](#tc-013344)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-013343](#tc-013343) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L840)) | `needs_client_input` | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined | Required field Prompt Code omitted | [TD-TC-013343.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013343.json) |
| [TC-013344](#tc-013344) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L841)) | `needs_client_input` | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only Required field Prompt Code sent empty → declined | Required field Prompt Code sent empty | [TD-TC-013344.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013344.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-013343 | 1 | [TD-TC-013343.json line 11](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013343.json#L11) → `Standard Message Data Segment → AccountNumber` | `4503747657183513` | Declared stand-in (awaiting_client_value): Account Number |
| TC-013344 | 1 | [TD-TC-013344.json line 11](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013344.json#L11) → `Standard Message Data Segment → AccountNumber` | `4222412468453395` | Declared stand-in (awaiting_client_value): Account Number |

### Expected behavior

- Client to supply the value; recalculate the segment length when it is filled in.

### Why it matters

- Declared stand-in: test_data_meta/TD-TC-013343.meta.json lists AccountNumber = '4503747657183513' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '4503747657183513'.

### Acceptance criteria

- Client to supply the value; recalculate the segment length when it is filled in.

**Test data excerpt - [TC-013343](#tc-013343), step 1, `TD-TC-013343.json` (selected fields, actual then expected):**

```jsonc
// actual - line 11
"AccountNumber": "4503747657183513",
// expected
"AccountNumber": "4503747657183513",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).; I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d11"></a>

## Defect 11: Other points to confirm

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 2 shown (76 in the run) · **Defect id:** S-05 (also in 27-11 (76 test cases))

<details><summary>All 76 test cases of the run with this defect (click to expand)</summary>

[TC-012489](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L25), [TC-012490](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L26), [TC-012535](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L71), [TC-012536](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L72), [TC-012579](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L109), [TC-012580](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L110), [TC-012629](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L153), [TC-012630](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L154), [TC-012669](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L186), [TC-012670](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L187), [TC-012710](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L221), [TC-012711](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L222), [TC-012751](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L257), [TC-012752](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L258), [TC-012796](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L294), [TC-012797](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L295), [TC-012845](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L343), [TC-012846](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L344), [TC-012848](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L346), [TC-012849](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L347), [TC-012850](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L348), [TC-012851](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L349), [TC-012852](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L350), [TC-012853](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L351), [TC-012854](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L352), [TC-012855](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L353), [TC-012856](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L354), [TC-012860](#tc-012860), [TC-012863](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L361), [TC-012868](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L366), [TC-012869](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L367), [TC-012871](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L369), [TC-012872](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L370), [TC-012873](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L371), [TC-012874](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L372), [TC-012875](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L373), [TC-012876](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L374), [TC-012877](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L375), [TC-012878](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L376), [TC-012879](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L377), [TC-012883](#tc-012883), [TC-012886](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L384), [TC-012901](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L399), [TC-012902](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L400), [TC-012921](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L419), [TC-012922](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L420), [TC-012941](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L439), [TC-012942](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L440), [TC-012961](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L459), [TC-012962](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L460), [TC-012981](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L479), [TC-012982](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L480), [TC-013001](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L499), [TC-013002](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L500), [TC-013245](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L743), [TC-013246](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L744), [TC-013247](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L745), [TC-013248](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L746), [TC-013249](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L747), [TC-013250](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L748), [TC-013251](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L749), [TC-013252](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L750), [TC-013257](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L755), [TC-013258](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L756), [TC-013259](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L757), [TC-013260](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L758), [TC-013261](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L759), [TC-013262](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L760), [TC-013263](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L761), [TC-013264](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L762), [TC-013275](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L773), [TC-013276](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L774), [TC-013285](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L783), [TC-013286](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L784), [TC-013295](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L793), [TC-013296](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L794)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-012860](#tc-012860) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L358)) | `requires_review` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-012860.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step1.auth-only.json), [TD-TC-012860.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step2.completion.json), [TD-TC-012860.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step3.totals.json) |
| [TC-012883](#tc-012883) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L381)) | `requires_review` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-012883.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step1.auth-only.json), [TD-TC-012883.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step2.completion.json), [TD-TC-012883.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-012860 | 2 | TD-TC-012860.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |
| TC-012883 | 2 | TD-TC-012883.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |

### Expected behavior

- Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130.

### Why it matters

- ATL105 says EMV data is not required on reversal transactions, but it says nothing about completions. The completion is a preauthorized Purchase/Capture (it carries the authorization's Approval Number).

### Acceptance criteria

- Confirm with BUYPASS / SME.

**Specification reference (ATL105, word for word):**

- Section 10.14.2.4 Supported Transaction Types (EMV), PDF p.161 (printed 10-82): "EMV data is not required on Reversal transactions." ([ATL105 text line 7663](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L7663))
- Element 5 Approval Number (Chapter 13), PDF p.368 (printed 13-28): "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ([ATL105 text line 21570](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21570))

<a id="d12"></a>

## Defect 12: Totals Request device versions are generated placeholders

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 4 shown (74 in the run) · **Defect id:** I-05 (also in 27-11 (74 test cases))

<details><summary>All 74 test cases of the run with this defect (click to expand)</summary>

[TC-012497](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L33), [TC-012498](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L34), [TC-012543](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L79), [TC-012544](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L80), [TC-012587](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L117), [TC-012588](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L118), [TC-012637](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L161), [TC-012638](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L162), [TC-012677](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L194), [TC-012678](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L195), [TC-012718](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L229), [TC-012719](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L230), [TC-012759](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L265), [TC-012760](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L266), [TC-012804](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L302), [TC-012805](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L303), [TC-012824](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L322), [TC-012825](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L323), [TC-012838](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L336), [TC-012839](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L337), [TC-012859](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L357), [TC-012860](#tc-012860), [TC-012861](#tc-012861), [TC-012882](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L380), [TC-012883](#tc-012883), [TC-012884](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L382), [TC-012905](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L403), [TC-012906](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L404), [TC-012907](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L405), [TC-012925](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L423), [TC-012926](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L424), [TC-012927](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L425), [TC-012945](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L443), [TC-012946](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L444), [TC-012947](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L445), [TC-012965](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L463), [TC-012966](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L464), [TC-012967](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L465), [TC-012985](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L483), [TC-012986](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L484), [TC-012987](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L485), [TC-013005](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L503), [TC-013006](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L504), [TC-013007](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L505), [TC-013019](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L517), [TC-013020](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L518), [TC-013021](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L519), [TC-013045](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L543), [TC-013046](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L544), [TC-013047](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L545), [TC-013056](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L554), [TC-013057](#tc-013057), [TC-013065](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L563), [TC-013066](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L564), [TC-013074](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L572), [TC-013075](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L573), [TC-013083](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L581), [TC-013084](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L582), [TC-013091](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L589), [TC-013092](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L590), [TC-013099](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L597), [TC-013100](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L598), [TC-013107](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L605), [TC-013108](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L606), [TC-013115](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L613), [TC-013116](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L614), [TC-013119](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L617), [TC-013123](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L621), [TC-013127](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L625), [TC-013130](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L628), [TC-013133](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L631), [TC-013136](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L634), [TC-013139](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L637), [TC-013142](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L640)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-012860](#tc-012860) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L358)) | `requires_review` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-012860.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step1.auth-only.json), [TD-TC-012860.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step2.completion.json), [TD-TC-012860.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step3.totals.json) |
| [TC-012883](#tc-012883) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L381)) | `requires_review` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-012883.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step1.auth-only.json), [TD-TC-012883.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step2.completion.json), [TD-TC-012883.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step3.totals.json) |
| [TC-012861](#tc-012861) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L359)) | `requires_review` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-012861.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012861.step1.auth-only.json), [TD-TC-012861.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012861.step2.totals.json) |
| [TC-013057](#tc-013057) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L555)) | `requires_review` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-013057.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013057.step1.return.json), [TD-TC-013057.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013057.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-012860 | 3 | [TD-TC-012860.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step3.totals.json#L5) → `Totals Data Segment` | `TNX1O98R, SP9BQ01Q, CYHYW0EM` | The device version fields of the Totals Request are generated values |
| TC-012883 | 3 | [TD-TC-012883.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step3.totals.json#L5) → `Totals Data Segment` | `T1WROZ2U, LOHXV3XI, EUK3YBG9` | The device version fields of the Totals Request are generated values |
| TC-012861 | 2 | [TD-TC-012861.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012861.step2.totals.json#L5) → `Totals Data Segment` | `QE4WLJVU, HPXWZ2WN, TDXI9TOT` | The device version fields of the Totals Request are generated values |
| TC-013057 | 2 | [TD-TC-013057.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013057.step2.totals.json#L5) → `Totals Data Segment` | `DBP6Z5CZ, 0KS2EMHU, LWL8FEPE` | The device version fields of the Totals Request are generated values |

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

**Test data excerpt - [TC-012860](#tc-012860), step 3, `TD-TC-012860.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d13"></a>

## Defect 13: Totals: Authorization Only (AO) bucket after the flow

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 2 shown (10 in the run) · **Defect id:** S-02 (also in 27-11 (10 test cases))

<details><summary>All 10 test cases of the run with this defect (click to expand)</summary>

[TC-012860](#tc-012860), [TC-012883](#tc-012883), [TC-012906](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L404), [TC-012926](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L424), [TC-012946](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L444), [TC-012966](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L464), [TC-012986](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L484), [TC-013006](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L504), [TC-013020](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L518), [TC-013046](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L544)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-012860](#tc-012860) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L358)) | `requires_review` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-012860.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step1.auth-only.json), [TD-TC-012860.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step2.completion.json), [TD-TC-012860.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step3.totals.json) |
| [TC-012883](#tc-012883) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L381)) | `requires_review` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-012883.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step1.auth-only.json), [TD-TC-012883.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step2.completion.json), [TD-TC-012883.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-012860 | 3 | [TD-TC-012860.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step3.totals.json#L5) → `Totals Data Segment` | `CC  ` | The Authorization Only step has no AO bucket in the totals |
| TC-012883 | 3 | [TD-TC-012883.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step3.totals.json#L5) → `Totals Data Segment` | `CC  ` | The Authorization Only step has no AO bucket in the totals |

### Expected behavior

- Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.

### Why it matters

- Section 12.6 lists Preauthorization (AO) as bucket 4, and the grand total leaves the AO bucket out. This flow has an approved Authorization Only, but only the CC bucket is sent. ATL105 says cancellations subtract from the AO bucket; it does not say whether a completed authorization stays in it.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" ([ATL105 text line 3719](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3719))

**Test data excerpt - [TC-012860](#tc-012860), step 3, `TD-TC-012860.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d14"></a>

## Defect 14: Expected Response Code not stated for a step, or several codes accepted

**Priority:** Medium · **Kind:** Test case issue to correct · **Test cases:** 2 shown (297 in the run) · **Defect id:** C-04 (also in 27-11 (299 test cases))

<details><summary>All 297 test cases of the run with this defect (click to expand)</summary>

[TC-012487](#tc-012487), [TC-012488](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L24), [TC-012489](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L25), [TC-012491](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L27), [TC-012493](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L29), [TC-012494](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L30), [TC-012495](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L31), [TC-012496](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L32), [TC-012497](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L33), [TC-012533](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L69), [TC-012534](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L70), [TC-012535](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L71), [TC-012537](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L73), [TC-012539](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L75), [TC-012540](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L76), [TC-012541](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L77), [TC-012542](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L78), [TC-012543](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L79), [TC-012554](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L90), [TC-012577](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L107), [TC-012578](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L108), [TC-012579](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L109), [TC-012581](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L111), [TC-012583](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L113), [TC-012584](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L114), [TC-012585](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L115), [TC-012586](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L116), [TC-012587](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L117), [TC-012598](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L128), [TC-012599](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L129), [TC-012600](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L130), [TC-012601](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L131), [TC-012602](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L132), [TC-012603](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L133), [TC-012604](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L134), [TC-012605](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L135), [TC-012627](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L151), [TC-012628](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L152), [TC-012629](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L153), [TC-012631](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L155), [TC-012633](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L157), [TC-012634](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L158), [TC-012635](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L159), [TC-012636](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L160), [TC-012637](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L161), [TC-012667](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L184), [TC-012668](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L185), [TC-012669](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L186), [TC-012671](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L188), [TC-012673](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L190), [TC-012674](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L191), [TC-012675](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L192), [TC-012676](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L193), [TC-012677](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L194), [TC-012708](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L219), [TC-012709](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L220), [TC-012710](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L221), [TC-012712](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L223), [TC-012714](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L225), [TC-012715](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L226), [TC-012716](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L227), [TC-012717](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L228), [TC-012718](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L229), [TC-012749](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L255), [TC-012750](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L256), [TC-012751](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L257), [TC-012753](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L259), [TC-012755](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L261), [TC-012756](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L262), [TC-012757](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L263), [TC-012758](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L264), [TC-012759](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L265), [TC-012794](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L292), [TC-012795](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L293), [TC-012796](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L294), [TC-012798](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L296), [TC-012800](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L298), [TC-012801](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L299), [TC-012802](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L300), [TC-012803](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L301), [TC-012804](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L302), [TC-012812](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L310), [TC-012819](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L317), [TC-012820](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L318), [TC-012821](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L319), [TC-012822](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L320), [TC-012823](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L321), [TC-012824](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L322), [TC-012833](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L331), [TC-012834](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L332), [TC-012835](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L333), [TC-012836](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L334), [TC-012837](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L335), [TC-012838](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L336), [TC-012847](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L345), [TC-012849](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L347), [TC-012850](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L348), [TC-012853](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L351), [TC-012857](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L355), [TC-012858](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L356), [TC-012859](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L357), [TC-012870](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L368), [TC-012872](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L370), [TC-012873](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L371), [TC-012876](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L374), [TC-012880](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L378), [TC-012881](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L379), [TC-012882](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L380), [TC-012888](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L386), [TC-012895](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L393), [TC-012897](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L395), [TC-012898](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L396), [TC-012901](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L399), [TC-012903](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L401), [TC-012904](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L402), [TC-012905](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L403), [TC-012915](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L413), [TC-012917](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L415), [TC-012918](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L416), [TC-012921](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L419), [TC-012923](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L421), [TC-012924](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L422), [TC-012925](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L423), [TC-012935](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L433), [TC-012937](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L435), [TC-012938](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L436), [TC-012941](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L439), [TC-012943](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L441), [TC-012944](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L442), [TC-012945](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L443), [TC-012955](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L453), [TC-012957](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L455), [TC-012958](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L456), [TC-012961](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L459), [TC-012963](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L461), [TC-012964](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L462), [TC-012965](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L463), [TC-012975](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L473), [TC-012977](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L475), [TC-012978](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L476), [TC-012981](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L479), [TC-012983](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L481), [TC-012984](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L482), [TC-012985](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L483), [TC-012995](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L493), [TC-012997](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L495), [TC-012998](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L496), [TC-013001](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L499), [TC-013003](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L501), [TC-013004](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L502), [TC-013005](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L503), [TC-013015](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L513), [TC-013017](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L515), [TC-013018](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L516), [TC-013019](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L517), [TC-013024](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L522), [TC-013025](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L523), [TC-013026](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L524), [TC-013027](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L525), [TC-013028](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L526), [TC-013029](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L527), [TC-013041](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L539), [TC-013043](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L541), [TC-013044](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L542), [TC-013045](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L543), [TC-013051](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L549), [TC-013052](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L550), [TC-013053](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L551), [TC-013054](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L552), [TC-013055](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L553), [TC-013056](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L554), [TC-013057](#tc-013057), [TC-013058](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L556), [TC-013060](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L558), [TC-013061](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L559), [TC-013062](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L560), [TC-013063](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L561), [TC-013064](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L562), [TC-013065](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L563), [TC-013066](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L564), [TC-013067](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L565), [TC-013069](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L567), [TC-013070](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L568), [TC-013071](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L569), [TC-013072](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L570), [TC-013073](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L571), [TC-013074](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L572), [TC-013075](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L573), [TC-013077](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L575), [TC-013078](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L576), [TC-013079](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L577), [TC-013080](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L578), [TC-013081](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L579), [TC-013082](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L580), [TC-013083](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L581), [TC-013084](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L582), [TC-013086](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L584), [TC-013087](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L585), [TC-013088](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L586), [TC-013089](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L587), [TC-013090](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L588), [TC-013091](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L589), [TC-013092](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L590), [TC-013094](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L592), [TC-013095](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L593), [TC-013096](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L594), [TC-013097](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L595), [TC-013098](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L596), [TC-013099](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L597), [TC-013100](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L598), [TC-013102](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L600), [TC-013103](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L601), [TC-013104](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L602), [TC-013105](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L603), [TC-013106](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L604), [TC-013107](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L605), [TC-013108](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L606), [TC-013110](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L608), [TC-013111](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L609), [TC-013112](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L610), [TC-013113](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L611), [TC-013114](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L612), [TC-013115](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L613), [TC-013116](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L614), [TC-013118](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L616), [TC-013119](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L617), [TC-013120](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L618), [TC-013122](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L620), [TC-013123](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L621), [TC-013124](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L622), [TC-013126](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L624), [TC-013127](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L625), [TC-013129](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L627), [TC-013130](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L628), [TC-013132](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L630), [TC-013133](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L631), [TC-013135](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L633), [TC-013136](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L634), [TC-013138](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L636), [TC-013139](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L637), [TC-013141](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L639), [TC-013142](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L640), [TC-013173](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L671), [TC-013177](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L675), [TC-013181](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L679), [TC-013184](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L682), [TC-013187](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L685), [TC-013190](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L688), [TC-013193](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L691), [TC-013209](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L707) and 47 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-012487](#tc-012487) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L23)) | `needs_client_input` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved | Valid flow: Purchase/Capture -> Purchase Reversal | [TD-TC-012487.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012487.step1.purchase.json), [TD-TC-012487.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012487.step2.reversal.json) |
| [TC-013057](#tc-013057) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L555)) | `requires_review` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-013057.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013057.step1.return.json), [TD-TC-013057.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013057.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-012487 | - | test case record [test_cases.jsonl line 23](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L23) → `expected_response.response_code (step 2)` | `expected_response.response_code (step 2)` = `null` | The test case accepts several Response Codes instead of one |
| TC-013057 | - | test case record [test_cases.jsonl line 555](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L555) → `step 1 expected_response` | `step 1 expected_response` = `null` | The test case does not state the expected Response Code |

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

<a id="d15"></a>

## Defect 15: Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (8 in the run) · **Defect id:** S-06 (also in 27-11 (8 test cases))

<details><summary>All 8 test cases of the run with this defect (click to expand)</summary>

[TC-013057](#tc-013057), [TC-013066](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L564), [TC-013075](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L573), [TC-013084](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L582), [TC-013092](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L590), [TC-013100](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L598), [TC-013108](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L606), [TC-013116](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L614)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-013057](#tc-013057) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L555)) | `requires_review` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-013057.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013057.step1.return.json), [TD-TC-013057.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013057.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-013057 | 2 | [TD-TC-013057.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013057.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

### Why it matters

- Section 9.2: a Merchandise Return increases the count and decreases the dollar amount, so the card bucket nets to count 00001 and amount -$15.00. Card Type Total Amount (Element 15) is a fixed-length unsigned 8-digit amount and ATL105 does not say how a negative net amount is sent; the file sends 00000000.

### Acceptance criteria

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places" ([ATL105 text line 21868](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21868))

**Test data excerpt - [TC-013057](#tc-013057), step 2, `TD-TC-013057.step2.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; S-06: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
```

<a id="d16"></a>

## Defect 16: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Priority:** Low · **Kind:** Citation issue · **Test cases:** 3 shown (94 in the run) · **Defect id:** Q-03 (also in 27-11 (95 test cases))

<details><summary>All 94 test cases of the run with this defect (click to expand)</summary>

[TC-012466](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L2), [TC-012472](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L8), [TC-012473](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L9), [TC-012477](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L13), [TC-012489](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L25), [TC-012490](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L26), [TC-012494](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L30), [TC-012511](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L47), [TC-012517](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L53), [TC-012518](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L54), [TC-012522](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L58), [TC-012535](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L71), [TC-012536](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L72), [TC-012540](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L76), [TC-012555](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L91), [TC-012562](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L96), [TC-012566](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L100), [TC-012579](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L109), [TC-012580](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L110), [TC-012584](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L114), [TC-012597](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L127), [TC-012606](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L136), [TC-012613](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L141), [TC-012617](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L145), [TC-012629](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L153), [TC-012630](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L154), [TC-012634](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L158), [TC-012645](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L169), [TC-012652](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L174), [TC-012656](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L178), [TC-012669](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L186), [TC-012670](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L187), [TC-012674](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L191), [TC-012687](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L204), [TC-012694](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L209), [TC-012698](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L213), [TC-012710](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L221), [TC-012711](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L222), [TC-012715](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L226), [TC-012727](#tc-012727), [TC-012734](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L243), [TC-012738](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L247), [TC-012751](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L257), [TC-012752](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L258), [TC-012756](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L262), [TC-012773](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L277), [TC-012780](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L282), [TC-012784](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L286), [TC-012796](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L294), [TC-012797](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L295), [TC-012801](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L299), [TC-012853](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L351), [TC-012854](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L352), [TC-012876](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L374), [TC-012877](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L375), [TC-012901](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L399), [TC-012902](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L400), [TC-012921](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L419), [TC-012922](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L420), [TC-012941](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L439), [TC-012942](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L440), [TC-012961](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L459), [TC-012962](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L460), [TC-012981](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L479), [TC-012982](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L480), [TC-013001](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L499), [TC-013002](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L500), [TC-013024](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L522), [TC-013025](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L523), [TC-013026](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L524), [TC-013027](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L525), [TC-013028](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L526), [TC-013029](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L527), [TC-013249](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L747), [TC-013250](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L748), [TC-013261](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L759), [TC-013262](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L760), [TC-013275](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L773), [TC-013276](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L774), [TC-013285](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L783), [TC-013286](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L784), [TC-013295](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L793), [TC-013296](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L794), [TC-013300](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L798), [TC-013306](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L804), [TC-013337](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L835), [TC-013338](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L836), [TC-013340](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L838), [TC-013342](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L839), [TC-013343](#tc-013343), [TC-013344](#tc-013344), [TC-013346](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L842), [TC-013347](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L843), [TC-013348](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L844)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-013343](#tc-013343) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L840)) | `needs_client_input` | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined | Required field Prompt Code omitted | [TD-TC-013343.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013343.json) |
| [TC-013344](#tc-013344) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L841)) | `needs_client_input` | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only Required field Prompt Code sent empty → declined | Required field Prompt Code sent empty | [TD-TC-013344.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013344.json) |
| [TC-012727](#tc-012727) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L238)) | `needs_client_input` | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-012727.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012727.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-013343 | - | test case record [test_cases.jsonl line 840](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L840) → `spec_basis[2]` | `spec_basis[2]` = `p.400: "Prompt Code: AN max 4"` | The quote cited for p.400 is not word-for-word in ATL105 |
| TC-013344 | - | test case record [test_cases.jsonl line 841](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L841) → `spec_basis[2]` | `spec_basis[2]` = `p.400: "Prompt Code: AN max 4"` | The quote cited for p.400 is not word-for-word in ATL105 |
| TC-012727 | - | test case record [test_cases.jsonl line 238](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L238) → `spec_basis[12]` | `spec_basis[12]` = `p.153: "stored credential POS Entry Mode value of '10'"` | The quote cited for p.153 is not word-for-word in ATL105 |

### Expected behavior

- Quote the text exactly as it appears: "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters).".
- Quote the text exactly as it appears on the page.

### Why it matters

- The test case quotes "Prompt Code: AN max 4" for p.400. Not word-for-word: all its words are on the cited page, but not in this form.

**BA explanation:** "Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule."

### Acceptance criteria

- Every spec_basis quote is ATL105 text, word for word, on the cited page and about this transaction.

**Specification reference (ATL105, word for word):**

- Element 78 Prompt Code (Chapter 13), PDF p.400 (printed 13-60): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." ([ATL105 text line 23036](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23036))

<a id="not-defects"></a>

## Not defects (shown so they are not raised again)

One row per kind of finding with its first example; each test case section below lists its own.

| Kind | Finding (first example) | Test cases | Actual | Where | Why it is correct |
|---|---|---|---|---|---|
| Information | Join Account Number and expiry with '=' in the wire message | [TC-012481](#tc-012481), [TC-012742](#tc-012742), [TC-012860](#tc-012860), [TC-012883](#tc-012883), [TC-013013](#tc-013013), [TC-012487](#tc-012487) | `4097646178495327 / 3001` | [TD-TC-012481.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012481.step2.reversal.json#L14), [TD-TC-012481.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012481.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 4097646178495327=3001. No change in the test data. |
| Intended violation of a negative test (correct) | Step 2: same sequence number as the original - check failed | [TC-012481](#tc-012481), [TC-012742](#tc-012742), [TC-013013](#tc-013013) | `000002` | [TD-TC-012481.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012481.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `124811`). |
| Intended violation of a negative test (correct) | Prompt Code is empty | [TC-013343](#tc-013343), [TC-013344](#tc-013344) | `(empty)` | [TD-TC-013343.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013343.json#L10) → `Standard Message Data Segment → PromptCode` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Prompt Code.`). |
| Intended violation of a negative test (correct) | Segment 100 is missing | [TC-013339](#tc-013339) | `(absent)` | TD-TC-013339.json | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Add Segment 100.`). |

<a id="test-data"></a>

## Test data - actual and expected, per test case

For each test case: its findings (actual value, where it is, what it should be), the test data as delivered (click to expand) and the expected test data - the same file with every change; each changed line ends with a `//` comment naming the defect id. Values in `<...>` must come from the client, BUYPASS or the previous response.

<a id="tc-012481"></a>

### TC-012481 (BR2_TS1_TC18) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8020` (Purchase reversal), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 17](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L17) · **Every field against ATL105:** [Result_MD_Folder/TC-012481.md](Result_MD_Folder/TC-012481.md) · **Step-by-step guide:** [TC-012481-Manual-Validation.md](Manual%20Validation/TC-012481-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Account Number is not valid | Test data defect | `4097646178495327` | [TD-TC-012481.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012481.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-09 | Account Number is not valid | Test data defect | `4097646178495327` | [TD-TC-012481.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012481.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-012481.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012481.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=5F8148CBAA9CFBD5, 9F36=AE8B, 9F37=E81A0566, 95=8000008000` | [TD-TC-012481.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012481.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-012481.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012481.step1.purchase.json#L9), [TD-TC-012481.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012481.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-012481.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012481.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `124811`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `4097646178495327 / 3001` | [TD-TC-012481.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012481.step2.reversal.json#L14), [TD-TC-012481.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012481.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 4097646178495327=3001. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-012481.step1.purchase.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "4097646178495327",
      "CardDiscretionaryBlockData": "300120165442732",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "124811",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000031010950580000080009A032601159C01009F02060000000015009F03060000000000009F0607A00000000310109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26085F8148CBAA9CFBD59F2701809F3303E0F0C89F34035E03029F3501229F3602AE8B9F3704E81A05669F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-012481.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",  // I-01: recalculate: 070 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "4097646178495327",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "300120165442732",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "124811",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000031010950580000080009A032601159C01009F02060000000015009F03060000000000009F0607A00000000310109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26085F8148CBAA9CFBD59F2701809F3303E0F0C89F34035E03029F3501229F3602AE8B9F3704E81A05669F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-012481.step2.reversal.json (click to expand)</summary>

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
        "CardType": "020"
      },
      "AccountNumber": "4097646178495327",
      "CardDiscretionaryBlockData": "3001",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "40YUP8",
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

<details open><summary>Test data - expected, step 2: TD-TC-012481.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "020"
      },
      "AccountNumber": "4097646178495327",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "3001",  // INFO: the wire message sends AccountNumber '=' this value: 4097646178495327=3001
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('124811') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "40YUP8",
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

<a id="tc-012742"></a>

### TC-012742 (BR2_TS7_TC11) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8020` (Purchase reversal), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 248](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L248) · **Every field against ATL105:** [Result_MD_Folder/TC-012742.md](Result_MD_Folder/TC-012742.md) · **Step-by-step guide:** [TC-012742-Manual-Validation.md](Manual%20Validation/TC-012742-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Account Number is not valid | Test data defect | `4188448142601316` | [TD-TC-012742.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012742.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-012742.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012742.step1.purchase.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| D-09 | Account Number is not valid | Test data defect | `4188448142601316` | [TD-TC-012742.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012742.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-012742.step2.reversal.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012742.step2.reversal.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-012742.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012742.step1.purchase.json#L9), [TD-TC-012742.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012742.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0527` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-012742.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012742.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `127421`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `4188448142601316 / 2705` | [TD-TC-012742.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012742.step2.reversal.json#L14), [TD-TC-012742.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012742.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 4188448142601316=2705. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-012742.step1.purchase.json (click to expand)</summary>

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
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "4188448142601316",
      "CardDiscretionaryBlockData": "0527",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "127421",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<details open><summary>Test data - expected, step 1: TD-TC-012742.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // I-01: recalculate: 059 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "4188448142601316",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "0527",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "127421",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<details><summary>Test data - actual, step 2: TD-TC-012742.step2.reversal.json (click to expand)</summary>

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
        "CardType": "020"
      },
      "AccountNumber": "4188448142601316",
      "CardDiscretionaryBlockData": "2705",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "4MWKUH",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<details open><summary>Test data - expected, step 2: TD-TC-012742.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "020"
      },
      "AccountNumber": "4188448142601316",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "2705",  // INFO: the wire message sends AccountNumber '=' this value: 4188448142601316=2705
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('127421') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "4MWKUH",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<a id="tc-013343"></a>

### TC-013343 (BR2_TS175_TC1) - Required field Prompt Code omitted

**Test name:** BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined. **What the test does:** step 1 sends `` (?), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 840](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L840) · **Every field against ATL105:** [Result_MD_Folder/TC-013343.md](Result_MD_Folder/TC-013343.md) · **Step-by-step guide:** [TC-013343-Manual-Validation.md](Manual%20Validation/TC-013343-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Account Number is not valid | Test data defect | `4503747657183513` | [TD-TC-013343.json line 11](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013343.json#L11) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `0228` | [TD-TC-013343.json line 12](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013343.json#L12) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| D-09 | Table 005 value is not valid | Test data defect | `021` | [TD-TC-013343.json line 35](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013343.json#L35) → `Variable Information Data Segment → VariableInformationSection[0]` | 021 |
| Q-03 | The quote cited for p.400 is not word-for-word in ATL105 | Citation issue | `spec_basis[2]` = `p.400: "Prompt Code: AN max 4"` | test case record [test_cases.jsonl line 840](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L840) → `spec_basis[2]` | Quote the text exactly as it appears: "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters).". |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `VZ15598162001` | [TD-TC-013343.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013343.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `4503747657183513` | [TD-TC-013343.json line 11](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013343.json#L11) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Prompt Code is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-013343.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013343.json#L10) → `Standard Message Data Segment → PromptCode` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Prompt Code.`). |

<details><summary>Test data - actual, step 1: TD-TC-013343.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "070",
      "InformationByte": "0",
      "TerminalIdentifier": "VZ15598162001",
      "PromptCode": "",
      "AccountNumber": "4503747657183513",
      "CardDiscretionaryBlockData": "0228",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "01",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "133431",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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
          "VariableInformation": "00"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-013343.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "070",  // D-13/I-01: recalculate: 053 + length of the track data + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": "",  // N-01: different from step None ('Populate Prompt Code.') on purpose - the rule this negative test breaks; keep
      "AccountNumber": "4503747657183513",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "<Track 2 data after '=': 2802 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 2802 (YYMM), service code, discretionary data - from the client's test card
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "01",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "133431",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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
          "VariableInformation": "00"
        }
      ]
    }
  }
}
```

</details>

<a id="tc-013344"></a>

### TC-013344 (BR2_TS174_TC1) - Required field Prompt Code sent empty

**Test name:** BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only Required field Prompt Code sent empty → declined. **What the test does:** step 1 sends `` (?), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 841](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L841) · **Every field against ATL105:** [Result_MD_Folder/TC-013344.md](Result_MD_Folder/TC-013344.md) · **Step-by-step guide:** [TC-013344-Manual-Validation.md](Manual%20Validation/TC-013344-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Account Number is not valid | Test data defect | `4222412468453395` | [TD-TC-013344.json line 11](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013344.json#L11) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `1227` | [TD-TC-013344.json line 12](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013344.json#L12) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| Q-03 | The quote cited for p.400 is not word-for-word in ATL105 | Citation issue | `spec_basis[2]` = `p.400: "Prompt Code: AN max 4"` | test case record [test_cases.jsonl line 841](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L841) → `spec_basis[2]` | Quote the text exactly as it appears: "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters).". |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-013344.json line 59](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013344.json#L59) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=FAC80503A3EB18D5, 9F36=46EC, 9F37=0E58495B, 95=8000008000` | [TD-TC-013344.json line 62](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013344.json#L62) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-04 | Contactless chip data reuses the contact tag set | Awaiting client input / run-time value | `22 tags, CVM 9F34 = 5E0302` | [TD-TC-013344.json line 62](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013344.json#L62) → `EMV Request Data Segment → EMVChipData` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `VZ15598162001` | [TD-TC-013344.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013344.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `4222412468453395` | [TD-TC-013344.json line 11](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013344.json#L11) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Prompt Code is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-013344.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013344.json#L10) → `Standard Message Data Segment → PromptCode` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Prompt Code.`). |

<details><summary>Test data - actual, step 1: TD-TC-013344.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "070",
      "InformationByte": "0",
      "TerminalIdentifier": "VZ15598162001",
      "PromptCode": "",
      "AccountNumber": "4222412468453395",
      "CardDiscretionaryBlockData": "1227",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "01",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "133441",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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
          "VariableInformation": "00"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "1000000007"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000031010950580000080009A032601029C01009F02060000000015009F03060000000000009F0607A00000000310109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608FAC80503A3EB18D59F2701809F3303E0F0C89F34035E03029F3501229F360246EC9F37040E58495B9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-013344.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "070",  // D-13/I-01: recalculate: 053 + length of the track data + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": "",  // N-01: different from step None ('Populate Prompt Code.') on purpose - the rule this negative test breaks; keep
      "AccountNumber": "4222412468453395",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "<Track 2 data after '=': 2712 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 2712 (YYMM), service code, discretionary data - from the client's test card
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "01",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "133441",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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
          "VariableInformation": "00"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "1000000007"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000031010950580000080009A032601029C01009F02060000000015009F03060000000000009F0607A00000000310109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608FAC80503A3EB18D59F2701809F3303E0F0C89F34035E03029F3501229F360246EC9F37040E58495B9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-012860"></a>

### TC-012860 (BR2_TS11_TC21) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3020` (POS Authorization Only), expected Response Code `2`; step 2 sends `0020` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 358](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L358) · **Every field against ATL105:** [Result_MD_Folder/TC-012860.md](Result_MD_Folder/TC-012860.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Account Number is not valid | Test data defect | `4832485946016689` | [TD-TC-012860.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-11 | Account Number is not valid | Test data defect | `4832485946016689` | [TD-TC-012860.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-012860.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-012860.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=B3D7056480B43468, 9F36=BE19, 9F37=71DD9862, 95=8000008000` | [TD-TC-012860.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `TNX1O98R, SP9BQ01Q, CYHYW0EM` | [TD-TC-012860.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-012860.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step1.auth-only.json#L9), [TD-TC-012860.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-012860.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `CC  ` | [TD-TC-012860.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `4832485946016689 / 2707` | [TD-TC-012860.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step2.completion.json#L14), [TD-TC-012860.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 4832485946016689=2707. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-012860.step1.auth-only.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "020"
      },
      "AccountNumber": "4832485946016689",
      "CardDiscretionaryBlockData": "270720186596243",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "128601",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000031010950580000080009A032601119C01009F02060000000015009F03060000000000009F0607A00000000310109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608B3D7056480B434689F2701809F3303E0F0C89F34035E03029F3501229F3602BE199F370471DD98629F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-012860.step1.auth-only.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",  // I-01: recalculate: 070 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "020"
      },
      "AccountNumber": "4832485946016689",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "270720186596243",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "128601",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000031010950580000080009A032601119C01009F02060000000015009F03060000000000009F0607A00000000310109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608B3D7056480B434689F2701809F3303E0F0C89F34035E03029F3501229F3602BE199F370471DD98629F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-012860.step2.completion.json (click to expand)</summary>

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
        "CardType": "020"
      },
      "AccountNumber": "4832485946016689",
      "CardDiscretionaryBlockData": "2707",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "128601",
      "ApprovalNumber": "NYENTG",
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

<details open><summary>Test data - expected, step 2: TD-TC-012860.step2.completion.json (changed lines end with //)</summary>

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
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "4832485946016689",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "2707",  // INFO: the wire message sends AccountNumber '=' this value: 4832485946016689=2707
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "128601",
      "ApprovalNumber": "NYENTG",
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

<details><summary>Test data - actual, step 3: TD-TC-012860.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "TNX1O98R",
      "SoftwareVersion": "SP9BQ01Q",
      "FirmwareVersion": "CYHYW0EM",
      "SequenceNumber": "128602",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "CC  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 3: TD-TC-012860.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "TNX1O98R",
      "SoftwareVersion": "SP9BQ01Q",
      "FirmwareVersion": "CYHYW0EM",
      "SequenceNumber": "128602",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "CC  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<a id="tc-012883"></a>

### TC-012883 (BR2_TS12_TC19) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3020` (POS Authorization Only), expected Response Code `2`; step 2 sends `0020` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 381](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L381) · **Every field against ATL105:** [Result_MD_Folder/TC-012883.md](Result_MD_Folder/TC-012883.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Account Number is not valid | Test data defect | `4012189133251743` | [TD-TC-012883.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-11 | Account Number is not valid | Test data defect | `4012189133251743` | [TD-TC-012883.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-012883.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-012883.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=C5E23E57EF94816A, 9F36=5D53, 9F37=AA93D5F6, 95=8000008000` | [TD-TC-012883.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-04 | Contactless chip data reuses the contact tag set | Awaiting client input / run-time value | `22 tags, CVM 9F34 = 5E0302` | [TD-TC-012883.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `T1WROZ2U, LOHXV3XI, EUK3YBG9` | [TD-TC-012883.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-012883.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step1.auth-only.json#L9), [TD-TC-012883.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-012883.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `CC  ` | [TD-TC-012883.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `4012189133251743 / 2707` | [TD-TC-012883.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step2.completion.json#L14), [TD-TC-012883.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 4012189133251743=2707. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-012883.step1.auth-only.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "020"
      },
      "AccountNumber": "4012189133251743",
      "CardDiscretionaryBlockData": "270720128451520",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "128831",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000031010950580000080009A032601119C01009F02060000000015009F03060000000000009F0607A00000000310109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608C5E23E57EF94816A9F2701809F3303E0F0C89F34035E03029F3501229F36025D539F3704AA93D5F69F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-012883.step1.auth-only.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",  // I-01: recalculate: 070 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "020"
      },
      "AccountNumber": "4012189133251743",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "270720128451520",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "128831",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000031010950580000080009A032601119C01009F02060000000015009F03060000000000009F0607A00000000310109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608C5E23E57EF94816A9F2701809F3303E0F0C89F34035E03029F3501229F36025D539F3704AA93D5F69F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-012883.step2.completion.json (click to expand)</summary>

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
        "CardType": "020"
      },
      "AccountNumber": "4012189133251743",
      "CardDiscretionaryBlockData": "2707",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "128831",
      "ApprovalNumber": "QNNUYX",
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

<details open><summary>Test data - expected, step 2: TD-TC-012883.step2.completion.json (changed lines end with //)</summary>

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
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "4012189133251743",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "2707",  // INFO: the wire message sends AccountNumber '=' this value: 4012189133251743=2707
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "128831",
      "ApprovalNumber": "QNNUYX",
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

<details><summary>Test data - actual, step 3: TD-TC-012883.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "T1WROZ2U",
      "SoftwareVersion": "LOHXV3XI",
      "FirmwareVersion": "EUK3YBG9",
      "SequenceNumber": "128832",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "CC  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 3: TD-TC-012883.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "T1WROZ2U",
      "SoftwareVersion": "LOHXV3XI",
      "FirmwareVersion": "EUK3YBG9",
      "SequenceNumber": "128832",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "CC  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<a id="tc-012465"></a>

### TC-012465 (BR2_TS1_TC2) - Happy path: Purchase/Capture approved

**Test name:** BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L1) · **Every field against ATL105:** [Result_MD_Folder/TC-012465.md](Result_MD_Folder/TC-012465.md) · **Step-by-step guide:** [TC-012465-Manual-Validation.md](Manual%20Validation/TC-012465-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Account Number is not valid | Test data defect | `4870813597449052` | [TD-TC-012465.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012465.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-012465.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012465.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=1C9B02047269952A, 9F36=87FE, 9F37=803AE9C2, 95=8000008000` | [TD-TC-012465.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012465.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-012465.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012465.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |

<details><summary>Test data - actual, step 1: TD-TC-012465.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "4870813597449052",
      "CardDiscretionaryBlockData": "311220132172596",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "124651",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000031010950580000080009A032601219C01009F02060000000015009F03060000000000009F0607A00000000310109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26081C9B02047269952A9F2701809F3303E0F0C89F34035E03029F3501229F360287FE9F3704803AE9C29F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-012465.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",  // I-01: recalculate: 070 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "4870813597449052",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "311220132172596",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "124651",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000031010950580000080009A032601219C01009F02060000000015009F03060000000000009F0607A00000000310109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26081C9B02047269952A9F2701809F3303E0F0C89F34035E03029F3501229F360287FE9F3704803AE9C29F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-012727"></a>

### TC-012727 (BR2_TS7_TC1) - Happy path: Purchase/Capture approved

**Test name:** BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 238](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L238) · **Every field against ATL105:** [Result_MD_Folder/TC-012727.md](Result_MD_Folder/TC-012727.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Account Number is not valid | Test data defect | `4049118607944712` | [TD-TC-012727.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012727.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-11 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-012727.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012727.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| Q-03 | The quote cited for p.153 is not word-for-word in ATL105 | Citation issue | `spec_basis[12]` = `p.153: "stored credential POS Entry Mode value of '10'"` | test case record [test_cases.jsonl line 238](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L238) → `spec_basis[12]` | Quote the text exactly as it appears on the page. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-012727.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012727.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0730` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |

<details><summary>Test data - actual, step 1: TD-TC-012727.json (click to expand)</summary>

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
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "4049118607944712",
      "CardDiscretionaryBlockData": "0730",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "127271",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<details open><summary>Test data - expected, step 1: TD-TC-012727.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // I-01: recalculate: 059 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "4049118607944712",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "0730",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "127271",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<a id="tc-012861"></a>

### TC-012861 (BR2_TS11_TC22) - Running total / state: Authorization Only approved -> Totals Request

**Test name:** BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3020` (POS Authorization Only), expected Response Code `2`; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 359](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L359) · **Every field against ATL105:** [Result_MD_Folder/TC-012861.md](Result_MD_Folder/TC-012861.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Account Number is not valid | Test data defect | `4489703749999356` | [TD-TC-012861.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012861.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-11 | Card Label (Totals) is not valid | Test data defect | `AO  ` | [TD-TC-012861.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012861.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00001500, grand total 00000000` | [TD-TC-012861.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012861.step2.totals.json#L5) → `Totals Data Segment` | Leave out the AO bucket and send Grand Total 00000000 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-012861.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012861.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=319AD46351E50969, 9F36=4E46, 9F37=71E6C9E3, 95=8000008000` | [TD-TC-012861.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012861.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `QE4WLJVU, HPXWZ2WN, TDXI9TOT` | [TD-TC-012861.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012861.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-012861.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012861.step1.auth-only.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |

<details><summary>Test data - actual, step 1: TD-TC-012861.step1.auth-only.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "020"
      },
      "AccountNumber": "4489703749999356",
      "CardDiscretionaryBlockData": "270420112888966",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "128611",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000031010950580000080009A032601119C01009F02060000000015009F03060000000000009F0607A00000000310109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608319AD46351E509699F2701809F3303E0F0C89F34035E03029F3501229F36024E469F370471E6C9E39F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-012861.step1.auth-only.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",  // I-01: recalculate: 070 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "020"
      },
      "AccountNumber": "4489703749999356",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "270420112888966",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "128611",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000031010950580000080009A032601119C01009F02060000000015009F03060000000000009F0607A00000000310109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608319AD46351E509699F2701809F3303E0F0C89F34035E03029F3501229F36024E469F370471E6C9E39F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-012861.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "QE4WLJVU",
      "SoftwareVersion": "HPXWZ2WN",
      "FirmwareVersion": "TDXI9TOT",
      "SequenceNumber": "128612",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "AO  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00001500"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-012861.step2.totals.json (changed lines end with //)</summary>

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Leave out the AO bucket and send Grand Total 00000000
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "QE4WLJVU",
      "SoftwareVersion": "HPXWZ2WN",
      "FirmwareVersion": "TDXI9TOT",
      "SequenceNumber": "128612",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "AO  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00001500"
    }
  }
}
```

</details>

<a id="tc-013339"></a>

### TC-013339 (BR2_TS29_TC1) - required segment 100 Standard Message Data Segment omitted

**Test name:** BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry required Standard Message Data Segment omitted → declined. **What the test does:** step 1 sends `` (?), expected Response Code `1`.

**Status:** `ready` · **AI result:** REVIEW - Yes, after the points to confirm are answered · **Test case record:** [test_cases.jsonl line 837](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L837) · **Every field against ATL105:** [Result_MD_Folder/TC-013339.md](Result_MD_Folder/TC-013339.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| C-07 | The 'different terminal' is a generated value not set up at BUYPASS | To confirm with BUYPASS / SME | `None` | [TD-TC-013339.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013339.json) → `Standard Message Data Segment → TerminalIdentifier` | Use a second real terminal of the same merchant. |
| N-01 | Segment 100 is missing | Intended violation of a negative test (correct) | `(absent)` | TD-TC-013339.json | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Add Segment 100.`). |

<details><summary>Test data - actual, step 1: TD-TC-013339.json (click to expand)</summary>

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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000031010950580000080009A032601139C01319F02060000000000009F03060000000000009F0607A00000000310109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608848E4F74BDC88E839F2701809F3303E0F0C89F34035E03029F3501229F3602C8279F37042680CF079F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-013339.json (changed lines end with //)</summary>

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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000031010950580000080009A032601139C01319F02060000000000009F03060000000000009F0607A00000000310109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608848E4F74BDC88E839F2701809F3303E0F0C89F34035E03029F3501229F3602C8279F37042680CF079F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-013013"></a>

### TC-013013 (BR2_TS19_TC4) - Single rule broken: Mail/Phone Authorization Only -> Mail/Phone Purchase with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `B020` (Mail/Phone Authorization Only), expected Response Code `2`; step 2 sends `6020` (Mail/Phone Purchase), expected Response Code `1`.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 511](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L511) · **Every field against ATL105:** [Result_MD_Folder/TC-013013.md](Result_MD_Folder/TC-013013.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Account Number is not valid | Test data defect | `4033240518795229` | [TD-TC-013013.step1.moto-auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013013.step1.moto-auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-09 | Account Number is not valid | Test data defect | `4033240518795229` | [TD-TC-013013.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013013.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-013013.step1.moto-auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013013.step1.moto-auth-only.json#L9), [TD-TC-013013.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013013.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-05 | Completion of a Mail/Phone Authorization Only: Transaction Type to confirm | To confirm with BUYPASS / SME | `6020` | [TD-TC-013013.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013013.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-013013.step2.completion.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013013.step2.completion.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `130131`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `4033240518795229 / 3011` | [TD-TC-013013.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013013.step2.completion.json#L14), [TD-TC-013013.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013013.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 4033240518795229=3011. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-013013.step1.moto-auth-only.json (click to expand)</summary>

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
        "TransactionType": "B",
        "CardType": "020"
      },
      "AccountNumber": "4033240518795229",
      "CardDiscretionaryBlockData": "1130",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "130131",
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

<details open><summary>Test data - expected, step 1: TD-TC-013013.step1.moto-auth-only.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // I-01: recalculate: 059 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "B",
        "CardType": "020"
      },
      "AccountNumber": "4033240518795229",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "1130",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "130131",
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

<details><summary>Test data - actual, step 2: TD-TC-013013.step2.completion.json (click to expand)</summary>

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
        "TransactionType": "6",
        "CardType": "020"
      },
      "AccountNumber": "4033240518795229",
      "CardDiscretionaryBlockData": "3011",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "BCQNZZ",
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

<details open><summary>Test data - expected, step 2: TD-TC-013013.step2.completion.json (changed lines end with //)</summary>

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
      "PromptCode": {  // S-05: Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0.
        "TransactionType": "6",
        "CardType": "020"
      },
      "AccountNumber": "4033240518795229",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "3011",  // INFO: the wire message sends AccountNumber '=' this value: 4033240518795229=3011
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('130131') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "BCQNZZ",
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

<a id="tc-012487"></a>

### TC-012487 (BR2_TS1_TC24) - Valid flow: Purchase/Capture -> Purchase Reversal

**Test name:** BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8020` (Purchase reversal), expected Response Code 0/2.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 23](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L23) · **Every field against ATL105:** [Result_MD_Folder/TC-012487.md](Result_MD_Folder/TC-012487.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Account Number is not valid | Test data defect | `4197534226763418` | [TD-TC-012487.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012487.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-11 | Account Number is not valid | Test data defect | `4197534226763418` | [TD-TC-012487.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012487.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 2)` = `null` | test case record [test_cases.jsonl line 23](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L23) → `expected_response.response_code (step 2)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-012487.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012487.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=9417054B7508716E, 9F36=0666, 9F37=7E631AE4, 95=8000008000` | [TD-TC-012487.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012487.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-012487.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012487.step1.purchase.json#L9), [TD-TC-012487.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012487.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `4197534226763418 / 3009` | [TD-TC-012487.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012487.step2.reversal.json#L14), [TD-TC-012487.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012487.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 4197534226763418=3009. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-012487.step1.purchase.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "4197534226763418",
      "CardDiscretionaryBlockData": "300920143320305",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "124871",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000031010950580000080009A032601259C01009F02060000000015009F03060000000000009F0607A00000000310109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26089417054B7508716E9F2701809F3303E0F0C89F34035E03029F3501229F360206669F37047E631AE49F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-012487.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",  // I-01: recalculate: 070 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "4197534226763418",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "300920143320305",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "124871",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000031010950580000080009A032601259C01009F02060000000015009F03060000000000009F0607A00000000310109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26089417054B7508716E9F2701809F3303E0F0C89F34035E03029F3501229F360206669F37047E631AE49F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-012487.step2.reversal.json (click to expand)</summary>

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
        "CardType": "020"
      },
      "AccountNumber": "4197534226763418",
      "CardDiscretionaryBlockData": "3009",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "124871",
      "ApprovalNumber": "DSGY6A",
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

<details open><summary>Test data - expected, step 2: TD-TC-012487.step2.reversal.json (changed lines end with //)</summary>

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
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "020"
      },
      "AccountNumber": "4197534226763418",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "3009",  // INFO: the wire message sends AccountNumber '=' this value: 4197534226763418=3009
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "124871",
      "ApprovalNumber": "DSGY6A",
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

<a id="tc-013057"></a>

### TC-013057 (BR2_TS21_TC7) - Running total / state: Merchandise Return approved -> Totals Request

**Test name:** BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `7020` (Merchandise return), expected Response Code 0/2; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 555](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L555) · **Every field against ATL105:** [Result_MD_Folder/TC-013057.md](Result_MD_Folder/TC-013057.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Account Number is not valid | Test data defect | `4634068812116161` | [TD-TC-013057.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013057.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 1 expected_response` = `null` | test case record [test_cases.jsonl line 555](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L555) → `step 1 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-013057.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013057.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=37D0C87F97512432, 9F36=16EC, 9F37=D9799990, 95=8000008000` | [TD-TC-013057.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013057.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `DBP6Z5CZ, 0KS2EMHU, LWL8FEPE` | [TD-TC-013057.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013057.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-013057.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013057.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-06 | The totals do not match the transactions of the flow | To confirm with BUYPASS / SME | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-013057.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013057.step2.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS how a negative net amount is reported in the Totals Request. |

<details><summary>Test data - actual, step 1: TD-TC-013057.step1.return.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "020"
      },
      "AccountNumber": "4634068812116161",
      "CardDiscretionaryBlockData": "320720116311573",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "130571",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000031010950580000080009A032601269C01209F02060000000015009F03060000000000009F0607A00000000310109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260837D0C87F975124329F2701809F3303E0F0C89F34035E03029F3501229F360216EC9F3704D97999909F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-013057.step1.return.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",  // I-01: recalculate: 070 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "020"
      },
      "AccountNumber": "4634068812116161",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "320720116311573",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "130571",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000031010950580000080009A032601269C01209F02060000000015009F03060000000000009F0607A00000000310109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260837D0C87F975124329F2701809F3303E0F0C89F34035E03029F3501229F360216EC9F3704D97999909F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-013057.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "DBP6Z5CZ",
      "SoftwareVersion": "0KS2EMHU",
      "FirmwareVersion": "LWL8FEPE",
      "SequenceNumber": "130572",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "CC  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-013057.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "DBP6Z5CZ",
      "SoftwareVersion": "0KS2EMHU",
      "FirmwareVersion": "LWL8FEPE",
      "SequenceNumber": "130572",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "CC  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

## How to demonstrate the defects during the BA discussion

1. **Other negative tests that break a second rule besides the one under test** - open [TC-012481](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L17) and read the test name and objective, then open [TD-TC-012481.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012481.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber`: actual `4097646178495327`; expected: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
2. **Card read from the chip or stripe, but the card data is only an MMYY expiry** - open [TC-013343](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L840) and read the test name and objective, then open [TD-TC-013343.json line 12](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013343.json#L12) → `Standard Message Data Segment → CardDiscretionaryBlockData`: actual `0228`; expected: `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.
3. **Totals Request does not match the transactions of the flow** - open [TC-012860](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L358) and read the test name and objective, then open [TD-TC-012860.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step3.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Count 00001, amount 00001500, grand total 00001500
4. **The Terminal Identifier is a generated placeholder, yet the test cases are marked ready** - open [TC-012481](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L17) and read the test name and objective, then open [TD-TC-012481.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012481.step1.purchase.json#L9), [TD-TC-012481.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012481.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821001`; expected: Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
5. **Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)** - open [TC-012860](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L358) and read the test name and objective, then open [TD-TC-012860.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber`: actual `4832485946016689`; expected: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
6. **'Different terminal' negative tests use a terminal BUYPASS does not know** - open [TC-013339](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L837) and read the test name and objective, then open [TD-TC-013339.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013339.json) → `Standard Message Data Segment → TerminalIdentifier`: actual `None`; expected: Use a second real terminal of the same merchant.
7. **Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed** - open [TC-013013](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L511) and read the test name and objective, then open [TD-TC-013013.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013013.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode`: actual `6020`; expected: Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0.
8. **EMV chip data is generated, not captured from a card or simulator** - open [TC-012481](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L17) and read the test name and objective, then open [TD-TC-012481.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012481.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum`: actual `2012091700000100000102171`; expected: Confirm the checksum of the host's current CA Public Key file before execution.
9. **Expiry format for stored credentials (entry mode 10) not stated** - open [TC-012742](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L248) and read the test name and objective, then open Card Discretionary Block Data (entry mode 10 steps): actual `0527`; expected: Confirm the expiry format for entry mode 10 with BUYPASS.
10. **Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)** - open [TC-013343](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L840) and read the test name and objective, then open [TD-TC-013343.json line 11](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013343.json#L11) → `Standard Message Data Segment → AccountNumber`: actual `4503747657183513`; expected: Client to supply the value; recalculate the segment length when it is filled in.
11. **Other points to confirm** - open [TC-012860](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L358) and read the test name and objective, then open TD-TC-012860.step2.completion.json: actual `(absent)`; expected: Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130.
12. **Totals Request device versions are generated placeholders** - open [TC-012860](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L358) and read the test name and objective, then open [TD-TC-012860.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step3.totals.json#L5) → `Totals Data Segment`: actual `TNX1O98R, SP9BQ01Q, CYHYW0EM`; expected: Use the versions of the certified device that runs the test.
13. **Totals: Authorization Only (AO) bucket after the flow** - open [TC-012860](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L358) and read the test name and objective, then open [TD-TC-012860.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step3.totals.json#L5) → `Totals Data Segment`: actual `CC  `; expected: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
14. **Expected Response Code not stated for a step, or several codes accepted** - open [TC-012487](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L23) and read the test name and objective, then open test case record [test_cases.jsonl line 23](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L23) → `expected_response.response_code (step 2)`: actual `expected_response.response_code (step 2)` = `null`; expected: State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
15. **Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts** - open [TC-013057](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L555) and read the test name and objective, then open [TD-TC-013057.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013057.step2.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
16. **ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context** - open [TC-013343](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L840) and read the test name and objective, then open test case record [test_cases.jsonl line 840](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl#L840) → `spec_basis[2]`: actual `spec_basis[2]` = `p.400: "Prompt Code: AN max 4"`; expected: Quote the text exactly as it appears: "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters).".

## Summary for BA

**16 defects in 13 of the 13 test cases; 5 of them are high priority.**

High priority:

- Other negative tests that break a second rule besides the one under test - 5 test case(s) (also in 27-11 (3 test cases)).
- Card read from the chip or stripe, but the card data is only an MMYY expiry - 2 test case(s) (also in 27-11 (4 test cases)).
- Totals Request does not match the transactions of the flow - 3 test case(s) (also in 27-11 (28 test cases)).
- The Terminal Identifier is a generated placeholder, yet the test cases are marked ready - 12 test case(s) (also in 27-11 (838 test cases)).
- Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) - 7 test case(s) (also in 27-11 (11 test cases)).

Medium and low priority: 'Different terminal' negative tests use a terminal BUYPASS does not know (1); Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed (1); EMV chip data is generated, not captured from a card or simulator (8); Expiry format for stored credentials (entry mode 10) not stated (2); Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (2); Other points to confirm (2); Totals Request device versions are generated placeholders (4); Totals: Authorization Only (AO) bucket after the flow (2); Expected Response Code not stated for a step, or several codes accepted (2); Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (1); ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (3).

The risk is misleading test results and coverage, not a demonstrated host defect: the requests must match the scenario each test claims, and nothing can run before the real client values are supplied.

## ATL105 v2026-5 compendium grounding

The validator quotes the ATL105 specification text of release 2026-4 (above). Every defect kind of this sheet is also linked to the rules of the BUYPASS ATL105 v2026-5 Reference Compendium (847 rules, recorded in `knowledge_base/atl105_knowledge.db`). **Basis** = the compendium rule states the requirement the defect checks; **related** = rules to read with the finding; **outside the compendium** = the requirement is in a chapter the compendium does not cover, so the 2026-4 text quoted above is the only basis. Each rule id below was checked against the knowledge base when this sheet was written.

| Defect id | Defect | Test cases in the run | Compendium basis (v2026-5) | Related rules | Outside the compendium |
|---|---|---:|---|---|---|
| D-09 | A negative test breaks more than the one rule it is meant to break | 267 | - | VARINFO-RULE-044, ELEM-A-RULE-112, CODE-RULE-033, ELEM-A-RULE-016 | - |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | 2 | ELEM-A-RULE-010, ELEM-A-RULE-036 | VARINFO-RULE-013, ELEM-A-RULE-012 | - |
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | 28 | CODE-RULE-052, CODE-RULE-053, SEG-RULE-058, SEG-RULE-059 | SEG-RULE-057 | - |
| I-01 | Terminal Identifier is a generated placeholder | 843 | - | ELEM-A-RULE-111, ELEM-A-RULE-112, SEG-RULE-008 | - |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | 576 | - | SEG-RULE-007, SEG-RULE-012, VARINFO-RULE-013, VARINFO-RULE-044, VARINFO-RULE-098, VARINFO-RULE-059, SEG-RULE-116 | - |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | 49 | - | ELEM-A-RULE-112, CODE-RULE-033, VARINFO-RULE-084 | - |
| S-05 | Other points to confirm | 86 | - | - | - |
| I-04 | EMV chip data is generated, not from a card / simulator | 241 | - | SEG-RULE-116, ELEM-B-RULE-083 | - |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | 297 | - | ELEM-A-RULE-090, ELEM-A-RULE-091, ELEM-A-RULE-092 | - |
| I-05 | Totals Request device versions are generated placeholders | 74 | - | SEG-RULE-055, SEG-RULE-056 | - |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | 106 | - | SEG-RULE-073, SEG-RULE-002 | - |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | 100 | - | CODE-RULE-024, VARINFO-RULE-060, ELEM-A-RULE-036, ELEM-A-RULE-016 | - |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | 10 | - | CODE-RULE-053, SEG-RULE-058 | - |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | 8 | - | CODE-RULE-052 | - |
| Q-03 | Quote is not word-for-word | 43 | - | - | - |
| Q-04 | Citation or device checkpoint from an unrelated section or document | 51 | - | - | - |

Basis rules, word for word from the compendium:

- **ELEM-A-RULE-010** (compendium p.79; spec p13-24, p13-31): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31"
- **ELEM-A-RULE-036** (compendium p.80; spec p13-32): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32"
- **CODE-RULE-052** (compendium p.292; spec p9-8): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8"
- **CODE-RULE-053** (compendium p.292; spec p9-8): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8"
- **SEG-RULE-058** (compendium p.39; spec p12-20): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)"
- **SEG-RULE-059** (compendium p.39; spec p12-20): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)"

### v2026-5 rule changes that touch this run

Segments sent by the run's requests: 100 (1,362), 102 (207), 105 (74), 111 (1,363), 130 (248). Appendix I tables sent in Segment 111: 003 (13), 004 (2), 005 (1,363), 006 (8), 007 (58), 012 (8), 013 (2), 014 (8), 018 (8), 028 (7), 029 (7), 030 (417), 031 (1,363), 032 (168), 040 (12), 041 (8), 042 (8), 044 (2), 049 (183), 055 (8), 060 (8), 071 (8), 082 (10).

10 rule(s) of these segments / tables are new or updated in v2026-5 - the AI review checks each one against the test data ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part A):

- **CODE-RULE-063** (compendium p.293; spec pAF-1, pI-88) [new in v2026-5]: "Incremental Auth (App AF): Seg 111 Table 082 Incremental Auth Data (Terminal Transaction Number, unique per terminal for each open IA) should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063). (new v2026-5) pAF-1, pI-88" - about segment 111
- **VARINFO-RULE-188** (compendium p.262; spec pI-81) [new in v2026-5]: "Table 078 → total ≤999; every product code in 078 also present in Product Code Data Segment 102; applicable taxes already included in Standard Segment Transaction Amount (new v2026-5) pI-81" - about segment 102
- **VARINFO-RULE-180** (compendium p.262; spec pI-73–pI-74, pI-78) [new in v2026-5]: "Table 065 → fixed 11 numeric; MasterCard/Maestro MPG ID only; Visa Enabler Verification Value must not be populated in 065 (use Table 071) (new v2026-5) pI-73–pI-74, pI-78" - about info table I-071
- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [new in v2026-5]: "Table 082 → TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes (new v2026-5) pI-88" - about info table I-082
- **VARINFO-RULE-197** (compendium p.263; spec pI-88) [new in v2026-5]: "Visa/MasterCard/Amex → Table 082 optional (highly encouraged with Table 063); absence not an error (new v2026-5) pI-88" - about info table I-082
- **ADDINFO-RULE-046** (compendium p.264; spec pK-26) [updated in v2026-5]: "Visa Fleet EMV 2.0 or MasterCard Enhanced Fleet EMV + I-049/18 = 2/3 + network returns → Table 034 (≤32); I-049/18 = 0/1 or absent → not returned (updated v2026-5) pK-26" - about info table I-049
- **ADDINFO-RULE-058** (compendium p.265; spec pK-30–pK-31) [new in v2026-5]: "Table 039 returned only when request had I-049/26; Table Length 001; value ∈ {1,2,3} (new v2026-5) pK-30–pK-31" - about info table I-049
- **ADDINFO-RULE-061** (compendium p.265; spec pK-33) [new in v2026-5]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y (new v2026-5) pK-33" - about info table I-049
- **ADDINFO-RULE-063** (compendium p.265; spec pK-33–pK-34) [new in v2026-5]: "Table 047 Visa Category Code returned only for card type Visa with I-049/30 in request; length 001; value ∈ {1 Issuer never approves, 2 cannot approve at this time, 3 data quality/revalidate} (new v2026-5) pK-33–pK-34" - about info table I-049
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [new in v2026-5]: "Table 032 sub-table 11 → Reserved; not interpreted as Online Refund/Refund Authorization Indicator (new v2026-5) pI-27" - about info table I-032

Also new or updated, but about other card brands or networks only (not checked for a Visa Credit run): ELEM-B-RULE-140, VARINFO-RULE-195, ADDINFO-RULE-051, ADDINFO-RULE-060, ADDINFO-RULE-062.

Retired in v2026-5 and never used as a basis: VARINFO-RULE-063, VARINFO-RULE-160 (Online Refund - Table 032 sub-table 11 and Appendix X are Reserved).

## AI review (Copilot) - recorded in the ATL105 knowledge base

<!-- ATL105-KB:AI-REVIEW:BEGIN -->
Run key `visa_credit:main:20261130-165656-52a756` - 28 result(s) recorded by the AI / SME review between 2026-11-30T18:11 and 2026-11-30T18:25: NEEDS_SME 12 · REJECTED 8 · COMPLIANT 5 · CONFIRMED 3. Every rule id and quote was checked against the ATL105 v2026-5 compendium when it was recorded (`add-finding` refuses anything else); corrected results are replaced by their correction.

| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | Rationale | By |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `c04a3ed5` | **COMPLIANT** | TC-012465 | NONE | Segment 111 -> Table 082 | `Table 082 (absent)` | Table 082 on Incremental Authorization transaction types | CODE-RULE-063 | high | Worklist main A1: Opened TD-TC-012465.json and its sidecar. The test case is a Purchase/Capture approved (BR2_TS1_TC2), not an Incremental Authorization series, so the rule's Table 082 expectation does not apply to this request. | copilot |
| 2 | `8cb96ee3` | **COMPLIANT** | TC-013216 | NONE | Segment 111 -> Table 078 | `(absent); ProductCode=400` | Table 078 constraints apply when Table 078 is sent | VARINFO-RULE-188 | high | Worklist main A2: Opened TD-TC-013216.json and its sidecar; tables sent: 005, 031, 030, not 078. The rule constrains Table 078 when it is sent and does not require inventing it for this request. | copilot |
| 3 | `c4ba4029` | **COMPLIANT** | TC-012477 | NONE | Segment 111 -> Tables 065 / 071 | `Table 065 (absent); Table 071 = 11197` | Table 065 only for a MasterCard/Maestro MPG ID; a Visa Enabler Verification Value goes in Table 071 | VARINFO-RULE-180 | high | Worklist main A3: Opened TD-TC-012477.json and its sidecar. The Visa Credit request does not populate Table 065, so it cannot misuse it for a non-MasterCard value. | copilot |
| 4 | `5589b4bf` | **NEEDS_SME** | TC-012486 | NONE | Segment 111 -> Table 082 | `6018; awaiting_client_value` | Unique TTN per open original IA; retained across its series | VARINFO-RULE-196 | medium | Worklist main A4: Opened TD-TC-012486.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. | copilot |
| 5 | `dcd6cb8b` | **COMPLIANT** | TC-012486 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 6018` | Optional for Visa Credit; presence or absence alone is not a defect | VARINFO-RULE-197 | high | Worklist main A5: Opened TD-TC-012486.json and its sidecar. This verdict checks the optionality of Table 082 for Visa Credit only, not the execution-time uniqueness of an awaited transaction number. | copilot |
| 6 | `55129bcd` | **NEEDS_SME** | TC-012508 | NONE | Request I-049/18; response K-034 | `I-049=111Y; gating sub-table 18 absent; no captured response` | Check a returned Table 034 against its request gate | ADDINFO-RULE-046 | medium | Worklist main A6: Opened TD-TC-012508.json and its sidecar. The request lacks Table 049 sub-table 18, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 7 | `b8660b48` | **NEEDS_SME** | TC-012508 | NONE | Request I-049/26; response K-039 | `I-049=111Y; gating sub-table 26 absent; no captured response` | Check a returned Table 039 against its request gate | ADDINFO-RULE-058 | medium | Worklist main A7: Opened TD-TC-012508.json and its sidecar. The request lacks Table 049 sub-table 26, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 8 | `b6d3f340` | **NEEDS_SME** | TC-012508 | NONE | Request I-049/27; response K-045 | `I-049=111Y; gating sub-table 27 absent; no captured response` | Check a returned Table 045 against its request gate | ADDINFO-RULE-061 | medium | Worklist main A8: Opened TD-TC-012508.json and its sidecar. The request lacks Table 049 sub-table 27, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 9 | `7e0024b1` | **NEEDS_SME** | TC-012508 | NONE | Request I-049/30; response K-047 | `I-049=111Y; gating sub-table 30 absent; no captured response` | Check a returned Table 047 against its request gate | ADDINFO-RULE-063 | medium | Worklist main A9: Opened TD-TC-012508.json and its sidecar. The request lacks Table 049 sub-table 30, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 10 | `7bc9baac` | **COMPLIANT** | TC-012727 | NONE | Segment 111 -> Table 032 | `08001C` | Do not send or interpret sub-table 11 as a refund authorization indicator | VARINFO-RULE-167 | high | Worklist main A10: Opened TD-TC-012727.json and its sidecar; Table 032 carries sub-table(s) 08, not the reserved sub-table 11. | copilot |
| 11 | `0be45503` | **REJECTED** | TC-012481 | D-09 (FIELD_2) | Segment 100 -> AccountNumber | `4097646178495327 (BIN 409764, 16 digits, check digit valid)` | A 16-digit Visa Credit account number with a valid check digit; the MasterCard range does not apply | ELEM-A-RULE-003 | high | Worklist main C1: Opened TD-TC-012481.step1.purchase.json line 14. The validator applies the MasterCard range 51-55 / 2221-2720 to every card, but this is a test of Visa Credit; the ATL105 Account Number format is variable up to 24 bytes and the value passes the check-digit test, so the MasterCard-r | copilot |
| 12 | `0bcd10ab` | **NEEDS_SME** | TC-013343 | D-13 (FIELD_12) | Step 1 Segment 100 -> CardDiscretionaryBlockData | `0228; Table 005=021` | Resolve the card-data layout against the actual source card data | ELEM-A-RULE-010 | medium | Worklist main C2: Opened TD-TC-013343.json (line 12) and the sidecar. The request uses partial magnetic-stripe entry mode 02. The basis rules describe Track 2 parsing of a swipe and the keyed expiry; they do not directly define this card-data content, so no layout is invented. | copilot |
| 13 | `96d1f166` | **CONFIRMED** | TC-012860 | D-01 (TOTALS_FLOW_MISMATCH) | Step 3 Segment 105 -> totals | `CC count 00001, amount 00000000, grand total 00000000` | count 00001, amount 00001500, grand total 00001500 for this flow | CODE-RULE-052 | high | Worklist main C3: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, bu | copilot |
| 14 | `b0e116c3` | **REJECTED** | TC-012465 | D-11 (FIELD_2) | Segment 100 -> AccountNumber | `4870813597449052 (BIN 487081, 16 digits, check digit valid)` | A 16-digit Visa Credit account number with a valid check digit; the MasterCard range does not apply | ELEM-A-RULE-003 | high | Worklist main C4: Opened TD-TC-012465.json line 14. The validator applies the MasterCard range 51-55 / 2221-2720 to every card, but this is a test of Visa Credit; the ATL105 Account Number format is variable up to 24 bytes and the value passes the check-digit test, so the MasterCard-range finding is | copilot |
| 15 | `a1a47815` | **REJECTED** | TC-013339 | C-07 (X_NEG_RANDOM_TERMINAL) | Segment 100 -> TerminalIdentifier | `Segment 100 omitted; no TerminalIdentifier` | Do not infer a different generated terminal from an omitted segment | - | high | Worklist main C5: Opened TD-TC-013339.json. The negative objective (required segment 100 Standard Message Data Segment omitted) omits Segment 100; the finding's empty value comes from that design, not from an unregistered terminal. The recorded C-07 filter also treats the generated terminal as an en | copilot |
| 16 | `31340e0c` | **NEEDS_SME** | TC-013013 | S-05 (X_MOTO_COMPLETION_CODE) | Step 2 Segment 100 -> PromptCode | `6020` | BUYPASS-confirmed Mail/Phone completion Transaction Type | - | medium | Worklist main C6: Opened both Mail/Phone requests and sidecars. The completion step sends Transaction Type 6; the worklist names the completion-code choice as unresolved and no compendium rule read here decides it, so no other code is substituted. Files opened: TD-TC-013013.step1.moto-auth-only.json | copilot |
| 17 | `06cf5397` | **NEEDS_SME** | TC-012487 | C-04 (EXPECTED_RESPONSE_OPEN) | Expected Response Code | `any of 0, 2` | An operation-specific Response Code oracle | - | medium | Worklist main C7: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-012487.step1.purchase. | copilot |
| 18 | `3051e2e9` | **NEEDS_SME** | TC-012860 | S-05 (EMV_COMPLETION_NO_CHIP_DATA) | Step 2 -> Segment 130 | `(absent)` | BUYPASS-confirmed chip-data requirements for this EMV completion | - | medium | Worklist main C8: Opened the original EMV request, the completion and their sidecars. The completion carries no chip-data segment; the worklist supplies no compendium basis that decides this completion-specific requirement. Files opened: TD-TC-012860.step1.auth-only.json, TD-TC-012860.step2.completi | copilot |
| 19 | `c3e3d045` | **NEEDS_SME** | TC-012727 | S-01 (COF_EXPIRY_FORMAT) | Segment 100 -> CardDiscretionaryBlockData | `0730` | Clarify the expiry format for stored credentials | ELEM-A-RULE-036 | medium | Worklist main C9: Opened TD-TC-012727.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. | copilot |
| 20 | `28156cf8` | **NEEDS_SME** | TC-012860 | S-02 (TOTALS_AO_BUCKET) | Segment 105 -> AO bucket | `CC  ` | Clarify the AO bucket treatment after the flow | CODE-RULE-053 | medium | Worklist main C10: Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-012860.step1.au | copilot |
| 21 | `e269db79` | **NEEDS_SME** | TC-013057 | S-06 (TOTALS_NEGATIVE_NET) | Segment 105 -> totals | `count 00001, amount 00000000, grand total 00000000` | BUYPASS-confirmed encoding of a negative amount after the return | CODE-RULE-052 | medium | Worklist main C11: Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-013057.step1.return.json, TD-TC-013057.step2.totals.json. | copilot |
| 22 | `d3bfe642` | **CONFIRMED** | TC-012507 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `4489588974125235` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E1: Opened TD-TC-012507.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected. | copilot |
| 23 | `d4ed60aa` | **REJECTED** | TC-012507 | D-09 (FIELD_2) | Segment 100 -> AccountNumber | `4489588974125235 (BIN 448958, 16 digits, check digit valid)` | A 16-digit Visa Credit account number with a valid check digit; the MasterCard range does not apply | ELEM-A-RULE-003 | high | Worklist main E2: Opened TD-TC-012507.json line 14 and its sidecar (Account Number declared as an awaited client value). The validator applies the MasterCard range 51-55 / 2221-2720 to every card, but this is a test of Visa Credit; the ATL105 Account Number format is variable up to 24 bytes and the  | copilot |
| 24 | `3f3f26a7` | **CONFIRMED** | TC-012499 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> EncryptedPINBlockData | `3B3B74EDEED5D6F41FE883F537FEE863595E` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E3: Opened TD-TC-012499.json (line 16) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected. | copilot |
| 25 | `c71c7f4c` | **REJECTED** | TC-012598 | D-11 (FIELD_2) | Segment 100 -> AccountNumber | `4313430775532446 (BIN 431343, 16 digits, check digit valid)` | A 16-digit Visa Credit account number with a valid check digit; the MasterCard range does not apply | ELEM-A-RULE-003 | high | Worklist main E4: Opened TD-TC-012598.json line 14 and its sidecar (Account Number declared as an awaited client value). The validator applies the MasterCard range 51-55 / 2221-2720 to every card, but this is a test of Visa Credit; the ATL105 Account Number format is variable up to 24 bytes and the  | copilot |
| 26 | `1e645f2b` | **REJECTED** | TC-012742 | D-09 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a Visa Credit card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P2 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-012742.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the  | copilot |
| 27 | `c7db4b81` | **REJECTED** | TC-012727 | D-11 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a Visa Credit card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P7 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-012727.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/ | copilot |
| 28 | `f2467382` | **REJECTED** | TC-012861 | D-11 (FIELD_105_13) | Step 2 Segment 105 -> CardLabel | `'AO'` | 'AO' (Section 9.2 category of this flow), as sent | - | high | Additional review of easy-read card P8 (FIELD_105_13, not in the worklist): opened TD-TC-012861.step1.auth-only.json, TD-TC-012861.step2.totals.json. The totals request (line 20) uses the 'AO' category and every financial step is an Authorization Only, which Section 9.2 groups under 'AO'. The valida | copilot |

Quoted compendium text (word for word, with the source it was verified in):

- **CODE-RULE-063** (compendium p.293; spec pAF-1, pI-88) [result 1]: "should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063)"
- **VARINFO-RULE-188** (compendium p.262; spec pI-81) [result 2]: "every product code in 078 also present in Product Code Data Segment 102"
- **VARINFO-RULE-180** (compendium p.262; spec pI-73–pI-74, pI-78) [result 3]: "Visa Enabler Verification Value must not be populated in 065 (use Table 071)"
- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [result 4]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes"
- **VARINFO-RULE-197** (compendium p.263; spec pI-88) [result 5]: "Table 082 optional (highly encouraged with Table 063); absence not an error"
- **ADDINFO-RULE-046** (compendium p.264; spec pK-26) [result 6]: "I-049/18 = 0/1 or absent → not returned"
- **ADDINFO-RULE-058** (compendium p.265; spec pK-30–pK-31) [result 7]: "Table 039 returned only when request had I-049/26"
- **ADDINFO-RULE-061** (compendium p.265; spec pK-33) [result 8]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y"
- **ADDINFO-RULE-063** (compendium p.265; spec pK-33–pK-34) [result 9]: "Table 047 Visa Category Code returned only for card type Visa with I-049/30 in request"
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [result 10]: "Table 032 sub-table 11 → Reserved"
- **ELEM-A-RULE-003** (compendium p.79; spec p13-23/24) [result 11]: "variable, ≤24 bytes"
- **ELEM-A-RULE-010** (compendium p.79; spec p13-24, p13-31) [result 12]: "Track 2 swipe → data between sentinels split at ="
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 13]: "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount"
- **ELEM-A-RULE-003** (compendium p.79; spec p13-23/24) [result 14]: "variable, ≤24 bytes"
- **ELEM-A-RULE-036** (compendium p.80; spec p13-32) [result 19]: "Manually keyed card → expiration date MMYY in No. 12"
- **CODE-RULE-053** (compendium p.292; spec p9-8) [result 20]: "Grand total excludes AO, SV1, SV3, SV4, HD"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 21]: "Merchandise Return +count/−amount"
- **ELEM-A-RULE-003** (compendium p.79; spec p13-23/24) [result 23]: "variable, ≤24 bytes"
- **ELEM-A-RULE-003** (compendium p.79; spec p13-23/24) [result 25]: "variable, ≤24 bytes"
- **ATL105 2026-3, PDF p.142** [result 26]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type"
- **ATL105 2026-3, PDF p.142** [result 27]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type"
- **ATL105 2026-3, PDF p.69** [result 28]: "AO Authorization only"
<!-- ATL105-KB:AI-REVIEW:END -->

<a id="appendix"></a>

## Appendix - run files checked, documents and how this sheet was produced

The run's `MANIFEST.json` lists 2,946 files with their SHA-256; 2,946 of them are in the folder. Files these test cases use:

| File | SHA-256 | Same as MANIFEST.json |
|---|---|---|
| [test_cases/test_cases.jsonl](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_cases/test_cases.jsonl) | `6ba95dc8d1d9e8e5…` | yes |
| [test_data/TD-TC-012481.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012481.step1.purchase.json) | `6a953309224e972a…` | yes |
| [test_data/TD-TC-012481.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012481.step2.reversal.json) | `8e42d408bc12be80…` | yes |
| [test_data/TD-TC-012742.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012742.step1.purchase.json) | `4769c7b41250e957…` | yes |
| [test_data/TD-TC-012742.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012742.step2.reversal.json) | `06dea3eedf451c12…` | yes |
| [test_data/TD-TC-013343.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013343.json) | `8081ea6e77974864…` | yes |
| [test_data/TD-TC-013344.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013344.json) | `73f4c302859d0bd4…` | yes |
| [test_data/TD-TC-012860.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step1.auth-only.json) | `adf296a20518a603…` | yes |
| [test_data/TD-TC-012860.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step2.completion.json) | `75cac8a8a16c03dc…` | yes |
| [test_data/TD-TC-012860.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012860.step3.totals.json) | `5b3336440b26386a…` | yes |
| [test_data/TD-TC-012883.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step1.auth-only.json) | `3f768a8a42f46330…` | yes |
| [test_data/TD-TC-012883.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step2.completion.json) | `b4f0d30044a949c9…` | yes |
| [test_data/TD-TC-012883.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012883.step3.totals.json) | `a9983e9f3c4c3388…` | yes |
| [test_data/TD-TC-012465.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012465.json) | `bacf6897f4221a88…` | yes |
| [test_data/TD-TC-012727.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012727.json) | `14ec8ffafefa93db…` | yes |
| [test_data/TD-TC-012861.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012861.step1.auth-only.json) | `0b5dc91e3f56ddca…` | yes |
| [test_data/TD-TC-012861.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012861.step2.totals.json) | `08a673c94d2068c4…` | yes |
| [test_data/TD-TC-013339.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013339.json) | `6562d8f85b9e0e30…` | yes |
| [test_data/TD-TC-013013.step1.moto-auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013013.step1.moto-auth-only.json) | `041e43bfd4a1e033…` | yes |
| [test_data/TD-TC-013013.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013013.step2.completion.json) | `2232015eb14a813c…` | yes |
| [test_data/TD-TC-012487.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012487.step1.purchase.json) | `5938e480597fd936…` | yes |
| [test_data/TD-TC-012487.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-012487.step2.reversal.json) | `9e7350cf5320914a…` | yes |
| [test_data/TD-TC-013057.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013057.step1.return.json) | `48d5ee3c25167c1a…` | yes |
| [test_data/TD-TC-013057.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/visa_credit/test_data/TD-TC-013057.step2.totals.json) | `d23dd340cb55274d…` | yes |

The other 1,414 test data files of the run were read as well, for the checks across test cases (Sequence Number per terminal, identical requests).

| Document | What it is |
|---|---|
| [Result_MD_Folder/ATL105-TD-Validation-Summary.md](Result_MD_Folder/ATL105-TD-Validation-Summary.md) | Summary: every finding with the ATL105 section, PDF page, printed page and exact text, how to check it by hand and the fix |
| [Result_MD_Folder/TC-012481.md](Result_MD_Folder/TC-012481.md) | BR2_TS1_TC18: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-012742.md](Result_MD_Folder/TC-012742.md) | BR2_TS7_TC11: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-013343.md](Result_MD_Folder/TC-013343.md) | BR2_TS175_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-013344.md](Result_MD_Folder/TC-013344.md) | BR2_TS174_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-012860.md](Result_MD_Folder/TC-012860.md) | BR2_TS11_TC21: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-012883.md](Result_MD_Folder/TC-012883.md) | BR2_TS12_TC19: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-012465.md](Result_MD_Folder/TC-012465.md) | BR2_TS1_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-012727.md](Result_MD_Folder/TC-012727.md) | BR2_TS7_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-012861.md](Result_MD_Folder/TC-012861.md) | BR2_TS11_TC22: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-013339.md](Result_MD_Folder/TC-013339.md) | BR2_TS29_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-013013.md](Result_MD_Folder/TC-013013.md) | BR2_TS19_TC4: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-012487.md](Result_MD_Folder/TC-012487.md) | BR2_TS1_TC24: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-013057.md](Result_MD_Folder/TC-013057.md) | BR2_TS21_TC7: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Manual Validation/TC-012481-Manual-Validation.md](Manual%20Validation/TC-012481-Manual-Validation.md) | BR2_TS1_TC18: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-012742-Manual-Validation.md](Manual%20Validation/TC-012742-Manual-Validation.md) | BR2_TS7_TC11: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-013343-Manual-Validation.md](Manual%20Validation/TC-013343-Manual-Validation.md) | BR2_TS175_TC1: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-013344-Manual-Validation.md](Manual%20Validation/TC-013344-Manual-Validation.md) | BR2_TS174_TC1: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-012465-Manual-Validation.md](Manual%20Validation/TC-012465-Manual-Validation.md) | BR2_TS1_TC2: step-by-step manual validation guide with the ATL105 extracts |

Produced with (from `core-auth-ai-validation-framework/regression-artifact-validator`): `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\visa_credit --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\visa_credit" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc`. The validator ran on all 844 test cases of the run; this sheet covers the test cases above.

