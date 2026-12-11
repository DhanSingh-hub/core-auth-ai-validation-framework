# MasterCard Credit run 24-11: defect demo sheet for the BA review

> <!-- ATL105-KB:EASY-READ --> **Easier to read:** [MasterCard_Credit_Defect_Sheet_Easy_Read.md](MasterCard_Credit_Defect_Sheet_Easy_Read.md) lists only the defects, each with one example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 2026-3 PDF page to check it by hand. This sheet keeps the full technical detail.

## Purpose and scope

This sheet validates the AI-generated run `run_set_24_11_mastercard` (main run, 973 test cases) with the ATL105 validator and the ATL105 v2026-5 knowledge base. It shows what changed since the previous recorded run, every defect the validator finds with all affected test cases, and the actual and expected test data of representative test cases. Every finding was produced by the ATL105 validator from the test case definitions and their test data files, every ATL105 text quoted here was found word for word on its PDF page, and every compendium rule cited was checked against the knowledge base.

| Item | Value |
|---|---|
| Run | [run_set_24_11_mastercard](../run_set_24_11_mastercard/) - MasterCard Credit run of 24 Nov 2026, build `mastercard-credit-generated-491d46d2cd` (only this run was used; its files were checked against the run's own MANIFEST.json - see the appendix) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-5 (November 06, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 (1).pdf` |
| Test cases | [TC-000219](#tc-000219), [TC-000271](#tc-000271), [TC-000948](#tc-000948), [TC-000949](#tc-000949), [TC-000952](#tc-000952), [TC-000954](#tc-000954), [TC-000030](#tc-000030), [TC-000437](#tc-000437), [TC-000459](#tc-000459), [TC-000950](#tc-000950), [TC-000963](#tc-000963), [TC-000141](#tc-000141), [TC-000343](#tc-000343), [TC-000438](#tc-000438), [TC-000972](#tc-000972), [TC-000973](#tc-000973), [TC-000586](#tc-000586), [TC-000111](#tc-000111), [TC-000633](#tc-000633) |
| AI result | FAIL 16 · BLOCKED 3 |
| Readiness | 10 `requires_review`, 8 `needs_client_input`, 1 `ready` |

- **TC** = test case: what the test says it will exercise (`test_cases.jsonl`, one test case per line).
- **TD** = test data: the request prepared for transmission to the host (`test_data/TD-TC-....json`).
- **DS** = data segment (Segment 100, 111, ...); **on the wire** = actually included in the transmitted request.
- **Element** = ATL105 data element (Chapter 13); **Table** = Variable Information table in Segment 111 (Appendix I).
- **FAIL** = must be fixed; **BLOCKED** = cannot run until a client or run-time value is supplied; **REVIEW** = to correct or to confirm with BUYPASS.

These are composition defects in the delivered test cases and test data, found by reading them against ATL105 - not observed production failures. No host transactions were executed for this review.

## What changed since the 20-11 run

The same validator (same ATL105 rules) was run on the 20-11 run (`Dhan_Singh_run_set_20-11`, 1,623 test cases, 2,010 test data files: FAIL 296 · BLOCKED 1,184 · DEVICE 143) and on this run (973 test cases, 1,522 test data files: FAIL 163 · BLOCKED 810), so the counts below can be compared. Both runs are recorded in the ATL105 knowledge base (run keys `Dhan_Singh_run_set_20-11:main:20261125-170307` and `run_set_24_11_mastercard:main:20261125-183353-e77f1d`). A regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.

### Defects the BA logged in earlier runs

| Logged defect | Defect id | What this run does | Status |
|---|---|---|---|
| BA review 19-11-2026 (GST) - Tax Type 1 = GST claimed but not sent (logged on the 16-11 run; still open in the 20-11 run, now on Purchase/Capture) | C-10 | no C-10 for 'Tax Type 1 = GST' in this run | **Not found in this run** - confirm it is fixed |
| BA review 16/19-11-2026 (Table 048 not sent, AI-team register N17-01) - Table 048 MasterCard Authentication Data claimed but not sent; fixed in the 20-11 run (now sent) | C-10 | no C-10 for 'Table 048' in this run | **Not found in this run** - confirm it is fixed |
| BA review 16/19-11-2026 (Table 048) - now sent, scope to confirm - Table 048 is now sent, but on POS purchases; ATL105 applies it to e-commerce 3-D Secure - confirm with BUYPASS | C-12 | no C-12 in this run | **Not found in this run** - confirm it is fixed |
| BA review 19-11-2026 (AVS Table 003 missing) - AVS information expected but no Table 003 sent; fixed in the 20-11 run (Table 003 waits for the client's AVS card data) | C-11 | no C-11 in this run | **Not found in this run** - confirm it is fixed |
| AI-team register N17-03 (Approval Number on an original Authorization Only) - Approval Number sent on an original Authorization Only; fixed in the 20-11 run | D-02 | 15 test case(s) still have D-02 | **Still open** |
| BA review 19-11-2026 (Segment 108) - Negative test premise not in ATL105 (Segment 108 left out although not required, TC-038607); that test is gone in 20-11, the defect type remains | C-02 | 3 test case(s) still have C-02 | **Still open** |
| BA review 19-11-2026 (AVS Table 003 missing) - fixed: Table 003 now waits for client data - AVS tests now carry Table 003 in Segment 111 with the client's AVS data still to supply; the tests are correctly not ready | I-03 | no I-03 for 'Table 003' in this run | **Not found in this run** - confirm it is fixed |

### Every defect kind - 20-11 run against this run (test cases with the finding)

| Id | Defect | Kind | 20-11 (1,623 TCs) | this run (973 TCs) | Change |
|---|---|---|---:|---:|---|
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | Test data defect | 38 | 28 | fewer |
| D-02 | Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply | Test data defect | 0 | 15 | **new** |
| D-09 | A negative test breaks more than the one rule it is meant to break | Test data defect | 87 | 7 | fewer |
| D-10 | Sequence Number used twice for new transactions on the same terminal | Test data defect | 0 | 8 | **new** |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | Test data defect | 3 | 14 | more |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | Test data defect | 39 | 10 | fewer |
| D-15 | Positive boundary test: the value is not at the documented limit or is not a valid value | Test data defect | 2 | 1 | fewer |
| D-16 | Follow-on step sends the keyed card's MMYY expiry instead of YYMM | Test data defect | 122 | 107 | fewer |
| C-01 | Same request as another test case but a different expected result | Test case defect | 0 | 2 | **new** |
| C-02 | Negative test premise contradicts ATL105 (the rule it claims to break does not exist) | Test case defect | 21 | 3 | fewer |
| C-10 | Positive test does not send the condition it claims (table, segment or field value) | Test case defect | 16 | 0 | **fixed** |
| C-03 | Test case marked 'ready' although its Terminal Identifier is a placeholder | Test case issue to correct | 289 | 0 | **fixed** |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | Test case issue to correct | 256 | 279 | more |
| C-05 | Test objective / name does not match the message sent or the expected result | Test case issue to correct | 2 | 0 | **fixed** |
| Q-01 | Quote not found in ATL105 or missing (generator note or other text cited as ATL105) | Citation issue | 136 | 23 | fewer |
| Q-02 | Quote is on a different page than cited | Citation issue | 387 | 1 | fewer |
| Q-03 | Quote is not word-for-word | Citation issue | 424 | 43 | fewer |
| Q-04 | Citation or device checkpoint from an unrelated section or document | Citation issue | 40 | 64 | more |
| I-01 | Terminal Identifier is a generated placeholder | Awaiting client input / run-time value | 1,478 | 972 | fewer |
| I-02 | Value filled in at run time from the previous response (expected for follow-on steps) | Awaiting client input / run-time value | 401 | 0 | **fixed** |
| I-03 | Variable Information table value awaited from the client (Segment 111 length to recalculate) | Awaiting client input / run-time value | 362 | 0 | **fixed** |
| I-04 | EMV chip data is generated, not from a card / simulator | Awaiting client input / run-time value | 384 | 282 | fewer |
| I-05 | Totals Request device versions are generated placeholders | Awaiting client input / run-time value | 84 | 74 | fewer |
| I-06 | Optional segment content is synthesized - real client data needed before an approval can be expected | Awaiting client input / run-time value | 56 | 0 | **fixed** |
| I-07 | Decline trigger needed: the request is identical to the approval test | Awaiting client input / run-time value | 21 | 0 | **fixed** |
| I-08 | No test data generated for a host test case | Awaiting client input / run-time value | 2 | 0 | **fixed** |
| I-09 | Segment 100 value awaited from the client (<AWAITING:...>) | Awaiting client input / run-time value | 163 | 0 | **fixed** |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | Awaiting client input / run-time value | 0 | 103 | **new** |
| C-06 | Time-out Reversal sent after a step that is expected to be answered | To confirm with BUYPASS / SME | 86 | 0 | **fixed** |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | To confirm with BUYPASS / SME | 49 | 49 | same |
| C-08 | Same request as another test case (difference only on the device / response side) | To confirm with BUYPASS / SME | 124 | 94 | fewer |
| C-09 | Segment sent although ATL105 scopes it to other card programs | To confirm with BUYPASS / SME | 2 | 0 | **fixed** |
| C-12 | Table 048 (MasterCard 3-D Secure authentication data) sent on a POS transaction | To confirm with BUYPASS / SME | 8 | 0 | **fixed** |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | To confirm with BUYPASS / SME | 172 | 107 | fewer |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | To confirm with BUYPASS / SME | 20 | 10 | fewer |
| S-03 | Segment length: ATL105 Field Separator rule of the segment is unclear | To confirm with BUYPASS / SME | 51 | 0 | **fixed** |
| S-04 | Network Token Input Indicator 'Y' while Element 2 carries a clear card number | To confirm with BUYPASS / SME | 26 | 0 | **fixed** |
| S-05 | Other points to confirm | To confirm with BUYPASS / SME | 25 | 80 | more |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | To confirm with BUYPASS / SME | 8 | 8 | same |

New in this run: **D-02**, **D-10**, **I-12**, **C-01**. Gone: C-03, C-05, C-06, C-09, C-10, C-12, I-02, I-03, I-06, I-07, I-08, I-09, S-03, S-04.

### Declared stand-in values

This run declares its run-time links and client values in `test_data_meta/<file>.meta.json` (`valueSubstitutions`), as its DELIVERY_CONTRACT.md describes: the test data carries a format-valid stand-in and the sidecar names what replaces it. 216 findings of checks that only compare the declared stand-in with the test case's placeholder (or with the original step) are reported as I-11 (run-time link) or I-12 (client value) - awaiting values, not defects (decision recorded in the knowledge base); each keeps the validator's own text. 15 findings on declared fields are kept as they are, because their check (format, presence, structure or test design) does not depend on the substituted value. The AI review checks one example of each kind ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part E).

| Validator finding | Rule | Declared as | Reported as | Findings |
|---|---|---|---|---:|
| D-09 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 191 |
| D-06 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 25 |
| D-02 | `FIELD_5` | runtime_link | D-02 (kept) | 8 |
| D-02 | `X_PIN_BLOCK_FORMAT` | awaiting_client_value | D-02 (kept) | 7 |

## Defects in this sheet

**In the run** = test cases of the whole run (973) with the defect; **shown** = test cases of this sheet. Each defect section lists every affected test case of the run.

| Defect | In the run | Shown | Kind | Defect id | Priority |
|---|---:|---:|---|---|---|
| [1. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#d1) | 107 | 2 | Test data defect | D-16 (also in 20-11 (122 test cases)) | High |
| [2. Other negative tests that break a second rule besides the one under test](#d2) | 7 | 4 | Test data defect | D-09 (also in 20-11 (8 test cases)) | High |
| [3. Card read from the chip or stripe, but the card data is only an MMYY expiry](#d3) | 10 | 3 | Test data defect | D-13 (also in 20-11 (39 test cases)) | High |
| [4. Totals Request does not match the transactions of the flow](#d4) | 28 | 3 | Test data defect | D-01 (also in 20-11 (38 test cases)) | High |
| [5. Negative tests whose premise is not in ATL105 - the expected decline is not justified](#d5) | 3 | 3 | Test case defect | C-02 (BA review 19-11-2026 (Segment 108); also in 20-11 (21 test cases)) | High |
| [6. The Terminal Identifier is a generated placeholder, yet the test cases are marked ready](#d6) | 972 | 18 | Awaiting client input / run-time value | I-01 (also in 20-11 (1,478 test cases)) | High |
| [7. Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)](#d7) | 14 | 4 | Test data defect | D-11 (also in 20-11 (3 test cases)) | High |
| [8. Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply](#d8) | 15 | 2 | Test data defect | D-02 (new in this run (0 test cases in 20-11)) | High |
| [9. Sequence Number used twice for new transactions on the same terminal](#d9) | 8 | 2 | Test data defect | D-10 (new in this run (0 test cases in 20-11)) | High |
| [10. Same request as another test case but a different expected result](#d10) | 2 | 2 | Test case defect | C-01 (new in this run (0 test cases in 20-11)) | High |
| [11. Positive boundary test: the value is not at the documented limit or is not a valid value](#d11) | 1 | 1 | Test data defect | D-15 (also in 20-11 (2 test cases)) | High |
| [12. 'Different terminal' negative tests use a terminal BUYPASS does not know](#d12) | 49 | 1 | To confirm with BUYPASS / SME | C-07 (also in 20-11 (49 test cases)) | Medium |
| [13. Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed](#d13) | 10 | 1 | To confirm with BUYPASS / SME | S-05 (also in 20-11 (10 test cases)) | Medium |
| [14. EMV chip data is generated, not captured from a card or simulator](#d14) | 282 | 9 | Awaiting client input / run-time value | I-04 (also in 20-11 (384 test cases)) | Medium |
| [15. Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)](#d15) | 103 | 1 | Awaiting client input / run-time value | I-12 (new in this run (0 test cases in 20-11)) | Medium |
| [16. Expected Response Code not stated for a step, or several codes accepted](#d16) | 279 | 4 | Test case issue to correct | C-04 (also in 20-11 (256 test cases)) | Medium |
| [17. Other points to confirm](#d17) | 70 | 4 | To confirm with BUYPASS / SME | S-05 (also in 20-11 (15 test cases)) | Medium |
| [18. Totals Request device versions are generated placeholders](#d18) | 74 | 4 | Awaiting client input / run-time value | I-05 (also in 20-11 (84 test cases)) | Medium |
| [19. Totals: Authorization Only (AO) bucket after the flow](#d19) | 10 | 2 | To confirm with BUYPASS / SME | S-02 (also in 20-11 (20 test cases)) | Medium |
| [20. Expiry format for stored credentials (entry mode 10) not stated](#d20) | 107 | 1 | To confirm with BUYPASS / SME | S-01 (also in 20-11 (172 test cases)) | Medium |
| [21. Same request as another test case (difference only on the device / response side)](#d21) | 94 | 1 | To confirm with BUYPASS / SME | C-08 (also in 20-11 (124 test cases)) | Medium |
| [22. Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts](#d22) | 8 | 1 | To confirm with BUYPASS / SME | S-06 (also in 20-11 (8 test cases)) | Medium |
| [23. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#d23) | 127 | 7 | Citation issue | Q-01, Q-04, Q-03 (also in 20-11 (831 test cases)) | Low |

<a id="d1"></a>

## Defect 1: Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Priority:** High · **Kind:** Test data defect · **Test cases:** 2 shown (107 in the run) · **Defect id:** D-16 (also in 20-11 (122 test cases))

<details><summary>All 107 test cases of the run with this defect (click to expand)</summary>

[TC-000219](#tc-000219), [TC-000220](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L220), [TC-000221](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L221), [TC-000229](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L229), [TC-000230](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L230), [TC-000233](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L233), [TC-000234](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L234), [TC-000235](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L235), [TC-000236](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L236), [TC-000237](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L237), [TC-000238](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L238), [TC-000239](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L239), [TC-000271](#tc-000271), [TC-000272](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L272), [TC-000273](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L273), [TC-000279](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L279), [TC-000280](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L280), [TC-000283](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L283), [TC-000284](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L284), [TC-000285](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L285), [TC-000286](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L286), [TC-000287](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L287), [TC-000288](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L288), [TC-000289](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L289), [TC-000300](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L300), [TC-000319](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L319), [TC-000320](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L320), [TC-000321](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L321), [TC-000327](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L327), [TC-000328](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L328), [TC-000331](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L331), [TC-000332](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L332), [TC-000333](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L333), [TC-000334](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L334), [TC-000335](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L335), [TC-000336](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L336), [TC-000337](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L337), [TC-000390](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L390), [TC-000391](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L391), [TC-000393](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L393), [TC-000394](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L394), [TC-000395](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L395), [TC-000398](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L398), [TC-000399](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L399), [TC-000400](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L400), [TC-000401](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L401), [TC-000402](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L402), [TC-000403](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L403), [TC-000408](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L408), [TC-000409](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L409), [TC-000410](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L410), [TC-000412](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L412), [TC-000413](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L413), [TC-000414](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L414), [TC-000415](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L415), [TC-000416](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L416), [TC-000417](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L417), [TC-000508](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L508), [TC-000509](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L509), [TC-000512](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L512), [TC-000516](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L516), [TC-000518](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L518), [TC-000519](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L519), [TC-000520](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L520), [TC-000527](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L527), [TC-000528](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L528), [TC-000531](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L531), [TC-000535](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L535), [TC-000537](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L537), [TC-000538](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L538), [TC-000539](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L539), [TC-000547](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L547), [TC-000548](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L548), [TC-000551](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L551), [TC-000555](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L555), [TC-000557](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L557), [TC-000558](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L558), [TC-000559](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L559), [TC-000584](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L584), [TC-000585](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L585), [TC-000588](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L588), [TC-000590](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L590), [TC-000591](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L591), [TC-000592](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L592), [TC-000614](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L614), [TC-000615](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L615), [TC-000618](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L618), [TC-000620](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L620), [TC-000621](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L621), [TC-000622](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L622), [TC-000664](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L664), [TC-000665](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L665), [TC-000666](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L666), [TC-000667](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L667), [TC-000668](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L668), [TC-000672](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L672), [TC-000673](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L673), [TC-000674](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L674), [TC-000675](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L675), [TC-000676](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L676), [TC-000680](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L680), [TC-000681](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L681), [TC-000682](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L682), [TC-000683](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L683), [TC-000684](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L684), [TC-000774](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L774), [TC-000779](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L779)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-000219](#tc-000219) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L219)) | `requires_review` | Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-000219.step1.purchase.json](../run_set_24_11_mastercard/test_data/TD-TC-000219.step1.purchase.json), [TD-TC-000219.step2.reversal.json](../run_set_24_11_mastercard/test_data/TD-TC-000219.step2.reversal.json) |
| [TC-000271](#tc-000271) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L271)) | `requires_review` | Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-000271.step1.purchase.json](../run_set_24_11_mastercard/test_data/TD-TC-000271.step1.purchase.json), [TD-TC-000271.step2.reversal.json](../run_set_24_11_mastercard/test_data/TD-TC-000271.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-000219 | 2 | [TD-TC-000219.step2.reversal.json line 15](../run_set_24_11_mastercard/test_data/TD-TC-000219.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0928` | Card Discretionary Block Data is not valid |
| TC-000271 | 2 | [TD-TC-000271.step2.reversal.json line 15](../run_set_24_11_mastercard/test_data/TD-TC-000271.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0431` | Card Discretionary Block Data is not valid |

### Expected behavior

- `CardDiscretionaryBlockData` = `2809` - the expiry as YYMM (the original's MMYY `0928` with month and year swapped), as every follow-on transaction sends it.

### Why this is a defect

- Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0928' (September 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2809'; the file repeats '0928', which read as YYMM is month '28' - not a valid month.
- Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0431' (April 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3104'; the file repeats '0431', which read as YYMM is month '31' - not a valid month.

**BA explanation:** "A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend."

### Acceptance criteria

- Every follow-on step of a keyed original (Table 005 entry mode 01) sends the expiry as YYMM: month and year of the original's MMYY swapped (0131 -> 3101).
- The Segment 100 length does not change (4 characters either way).
- A regression check compares the follow-on expiry with the original's MMYY.

**Specification reference (ATL105, word for word):**

- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." ([ATL105 text line 4564](../specifications/ATL105/docs/specs/extracted_text_new.txt#L4564))
- Section 10.1.1.2 Track Support, PDF p.81 (printed 10-2): "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." ([ATL105 text line 4062](../specifications/ATL105/docs/specs/extracted_text_new.txt#L4062))

**Test data excerpt - [TC-000219](#tc-000219), step 2, `TD-TC-000219.step2.reversal.json` (selected fields, actual then expected):**

```jsonc
// actual - line 15
"CardDiscretionaryBlockData": "0928",
// expected
"CardDiscretionaryBlockData": "2809",  // INFO: the wire message sends AccountNumber '=' this value: 5187270512804249=0928; D-16: expiry as YYMM - the original's MMYY 0928 with month and year swapped (follow-on transaction, Section 10.1.8.2)
```

<a id="d2"></a>

## Defect 2: Other negative tests that break a second rule besides the one under test

**Priority:** High · **Kind:** Test data defect · **Test cases:** 4 shown (7 in the run) · **Defect id:** D-09 (also in 20-11 (8 test cases))

<details><summary>All 7 test cases of the run with this defect (click to expand)</summary>

[TC-000948](#tc-000948), [TC-000949](#tc-000949), [TC-000952](#tc-000952), [TC-000954](#tc-000954), [TC-000960](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L960), [TC-000964](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L964), [TC-000971](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L971)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-000948](#tc-000948) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L948)) | `ready` | EMV Contact Chip Balance Inquiry required Standard Message Data Segment omitted → declined | required segment 100 Standard Message Data Segment omitted | [TD-TC-000948.json](../run_set_24_11_mastercard/test_data/TD-TC-000948.json) |
| [TC-000949](#tc-000949) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L949)) | `needs_client_input` | EMV Contact Chip Authorization Only Required field EMV Chip Data Length sent empty → declined | Required field EMV Chip Data Length sent empty | [TD-TC-000949.json](../run_set_24_11_mastercard/test_data/TD-TC-000949.json) |
| [TC-000952](#tc-000952) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L952)) | `needs_client_input` | SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined | Required field Prompt Code omitted | [TD-TC-000952.json](../run_set_24_11_mastercard/test_data/TD-TC-000952.json) |
| [TC-000954](#tc-000954) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L954)) | `needs_client_input` | SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Product Code contains a character outside its character type (N) → declined | Product Code contains a character outside its character type (N) | [TD-TC-000954.json](../run_set_24_11_mastercard/test_data/TD-TC-000954.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-000948 | 1 | [TD-TC-000948.json](../run_set_24_11_mastercard/test_data/TD-TC-000948.json) → `NumberofSegments` | `` | Number of Segments does not match the segments sent |
| TC-000949 | 1 | [TD-TC-000949.json line 7](../run_set_24_11_mastercard/test_data/TD-TC-000949.json#L7) → `EMV Request Data Segment → SegmentLength` | `0054` | Segment 130 length is wrong |
| TC-000952 | 1 | [TD-TC-000952.json line 35](../run_set_24_11_mastercard/test_data/TD-TC-000952.json#L35) → `Variable Information Data Segment → VariableInformationSection[0]` | `021` | Table 005 value is not valid |
| TC-000954 | 1 | [TD-TC-000954.json line 6](../run_set_24_11_mastercard/test_data/TD-TC-000954.json#L6) → `Product Code Data Segment → SegmentType` | `` | Product Code Data Segment: Segment Type is not 102 |
| TC-000954 | 1 | [TD-TC-000954.json line 7](../run_set_24_11_mastercard/test_data/TD-TC-000954.json#L7) → `Product Code Data Segment → SegmentLength` | `014` | Product Code Data Segment: Segment Length does not match the content |

### Expected behavior

- 02

### Why this is a defect

- '' is declared, but 2 segment(s) are present.
- '0054' is declared, but the segment adds up to 0201.
- '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90).
- Segment 102 has the fixed Segment Type value 102.
- '014' is declared, but the segment adds up to 011 with the Field Separator rule of Segment 102.

**BA explanation:** "A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told."

### Acceptance criteria

- Every field except the one under test is valid for the scenario; the other rule named in each finding is fixed.
- A regression check validates the whole request of each negative test except its deliberate field.

**Specification reference (ATL105, word for word):**

- Element 63 Number of Segments (Chapter 13), PDF p.395 (printed 13-55): "Variable length of up to two digits" ([ATL105 text line 22784](../specifications/ATL105/docs/specs/extracted_text_new.txt#L22784))
- Section 12.20 EMV Request Data Segment, PDF p.270 (printed 12-53): "Identifies the data segment's length, including Segment Type's length and Field Separators." ([ATL105 text line 15702](../specifications/ATL105/docs/specs/extracted_text_new.txt#L15702))
- Section 12.20 EMV Request Data Segment, PDF p.270 (printed 12-53): "A Field Separator follows the final EMV Additional Information Section." ([ATL105 text line 15681](../specifications/ATL105/docs/specs/extracted_text_new.txt#L15681))
- Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005), PDF p.555 (printed Appendix I-6): "Point-of-Service Entry Mode Information" ([ATL105 text line 29811](../specifications/ATL105/docs/specs/extracted_text_new.txt#L29811))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "02 Magnetic stripe read with partial track data" ([ATL105 text line 34754](../specifications/ATL105/docs/specs/extracted_text_new.txt#L34754))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.639 (printed Appendix J-2): "1 PIN entry capability (including both EMV Contact and Contactless)" ([ATL105 text line 34804](../specifications/ATL105/docs/specs/extracted_text_new.txt#L34804))
- Section 12.3 Product Code Data Segment, PDF p.229 (printed 12-12): "A Field Separator always follows Segment Type and Segment Length." ([ATL105 text line 13217](../specifications/ATL105/docs/specs/extracted_text_new.txt#L13217))
- Section 12.3 Product Code Data Segment, PDF p.229 (printed 12-12): "A Product Data Field Delimiter always follows Quantity and Unit Price." ([ATL105 text line 13220](../specifications/ATL105/docs/specs/extracted_text_new.txt#L13220))
- Section 12.3 Product Code Data Segment, PDF p.229 (printed 12-12): "A Field Separator follows Product Amount when Product Amount is the very last element in the segment." ([ATL105 text line 13218](../specifications/ATL105/docs/specs/extracted_text_new.txt#L13218))
- Section 12.3 Product Code Data Segment, PDF p.229 (printed 12-12): "It has a maximum length of 381 alphanumeric characters" ([ATL105 text line 13214](../specifications/ATL105/docs/specs/extracted_text_new.txt#L13214))
- Element 84 Segment Length (Chapter 13), PDF p.406 (printed 13-66): "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ([ATL105 text line 23312](../specifications/ATL105/docs/specs/extracted_text_new.txt#L23312))

**Test data excerpt - [TC-000949](#tc-000949), step 1, `TD-TC-000949.json` (selected fields, actual then expected):**

```jsonc
// actual - line 7
"SegmentLength": "083",
// expected
"SegmentLength": "083",  // D-09: 0201; I-01: recalculate: 070 + length of the real Terminal Identifier
```

<a id="d3"></a>

## Defect 3: Card read from the chip or stripe, but the card data is only an MMYY expiry

**Priority:** High · **Kind:** Test data defect · **Test cases:** 3 shown (10 in the run) · **Defect id:** D-13 (also in 20-11 (39 test cases))

<details><summary>All 10 test cases of the run with this defect (click to expand)</summary>

[TC-000030](#tc-000030), [TC-000084](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L84), [TC-000141](#tc-000141), [TC-000186](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L186), [TC-000374](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L374), [TC-000952](#tc-000952), [TC-000953](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L953), [TC-000961](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L961), [TC-000962](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L962), [TC-000970](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L970)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-000952](#tc-000952) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L952)) | `needs_client_input` | SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined | Required field Prompt Code omitted | [TD-TC-000952.json](../run_set_24_11_mastercard/test_data/TD-TC-000952.json) |
| [TC-000030](#tc-000030) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L30)) | `needs_client_input` | EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | Valid flow: Purchase/Capture partially approved -> Purchase Reversal for the approved amount | [TD-TC-000030.step1.purchase.json](../run_set_24_11_mastercard/test_data/TD-TC-000030.step1.purchase.json), [TD-TC-000030.step2.void.json](../run_set_24_11_mastercard/test_data/TD-TC-000030.step2.void.json) |
| [TC-000141](#tc-000141) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L141)) | `needs_client_input` | Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | Valid flow: Purchase/Capture partially approved -> Purchase Reversal for the approved amount | [TD-TC-000141.step1.purchase.json](../run_set_24_11_mastercard/test_data/TD-TC-000141.step1.purchase.json), [TD-TC-000141.step2.void.json](../run_set_24_11_mastercard/test_data/TD-TC-000141.step2.void.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-000952 | 1 | [TD-TC-000952.json line 12](../run_set_24_11_mastercard/test_data/TD-TC-000952.json#L12) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1030` | Card Discretionary Block Data is not valid |
| TC-000030 | 2 | [TD-TC-000030.step2.void.json line 15](../run_set_24_11_mastercard/test_data/TD-TC-000030.step2.void.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3005` | Card Discretionary Block Data is not valid |
| TC-000141 | 2 | [TD-TC-000141.step2.void.json line 15](../run_set_24_11_mastercard/test_data/TD-TC-000141.step2.void.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `2702` | Card Discretionary Block Data is not valid |

### Expected behavior

- `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.

### Why this is a defect

- '1030' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.

**BA explanation:** "Table 005 says the card was read (chip or magnetic stripe), so ATL105 expects the track data after the '=' (expiry YYMM, service code, discretionary data). The request sends only a 4-digit MMYY expiry, as for a keyed card - the message contradicts itself."

### Acceptance criteria

- A read card sends its Track 2 (equivalent) data after the '=' in Card Discretionary Block Data, or the test uses a keyed entry mode when only the expiry is known.

**Specification reference (ATL105, word for word):**

- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.371 (printed 13-31): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." ([ATL105 text line 21712](../specifications/ATL105/docs/specs/extracted_text_new.txt#L21712))
- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.371 (printed 13-31): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ([ATL105 text line 21710](../specifications/ATL105/docs/specs/extracted_text_new.txt#L21710))

**Test data excerpt - [TC-000952](#tc-000952), step 1, `TD-TC-000952.json` (selected fields, actual then expected):**

```jsonc
// actual - line 7
"SegmentLength": "070",
// expected
"SegmentLength": "070",  // D-13/I-01: recalculate: 053 + length of the track data + length of the real Terminal Identifier
// actual - line 12
"CardDiscretionaryBlockData": "1030",
// expected
"CardDiscretionaryBlockData": "<Track 2 data after '=': 3010 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 3010 (YYMM), service code, discretionary data - from the client's test card
```

<a id="d4"></a>

## Defect 4: Totals Request does not match the transactions of the flow

**Priority:** High · **Kind:** Test data defect · **Test cases:** 3 shown (28 in the run) · **Defect id:** D-01 (also in 20-11 (38 test cases))

<details><summary>All 28 test cases of the run with this defect (click to expand)</summary>

[TC-000437](#tc-000437), [TC-000438](#tc-000438), [TC-000459](#tc-000459), [TC-000460](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L460), [TC-000483](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L483), [TC-000484](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L484), [TC-000502](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L502), [TC-000503](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L503), [TC-000521](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L521), [TC-000522](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L522), [TC-000540](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L540), [TC-000541](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L541), [TC-000560](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L560), [TC-000561](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L561), [TC-000579](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L579), [TC-000580](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L580), [TC-000593](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L593), [TC-000594](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L594), [TC-000623](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L623), [TC-000624](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L624), [TC-000632](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L632), [TC-000641](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L641), [TC-000650](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L650), [TC-000660](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L660), [TC-000668](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L668), [TC-000676](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L676), [TC-000684](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L684), [TC-000692](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L692)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-000437](#tc-000437) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L437)) | `requires_review` | EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-000437.step1.auth-only.json](../run_set_24_11_mastercard/test_data/TD-TC-000437.step1.auth-only.json), [TD-TC-000437.step2.completion.json](../run_set_24_11_mastercard/test_data/TD-TC-000437.step2.completion.json), [TD-TC-000437.step3.totals.json](../run_set_24_11_mastercard/test_data/TD-TC-000437.step3.totals.json) |
| [TC-000459](#tc-000459) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L459)) | `requires_review` | EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-000459.step1.auth-only.json](../run_set_24_11_mastercard/test_data/TD-TC-000459.step1.auth-only.json), [TD-TC-000459.step2.completion.json](../run_set_24_11_mastercard/test_data/TD-TC-000459.step2.completion.json), [TD-TC-000459.step3.totals.json](../run_set_24_11_mastercard/test_data/TD-TC-000459.step3.totals.json) |
| [TC-000438](#tc-000438) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L438)) | `requires_review` | EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-000438.step1.auth-only.json](../run_set_24_11_mastercard/test_data/TD-TC-000438.step1.auth-only.json), [TD-TC-000438.step2.totals.json](../run_set_24_11_mastercard/test_data/TD-TC-000438.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-000437 | 3 | [TD-TC-000437.step3.totals.json line 5](../run_set_24_11_mastercard/test_data/TD-TC-000437.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-000459 | 3 | [TD-TC-000459.step3.totals.json line 5](../run_set_24_11_mastercard/test_data/TD-TC-000459.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-000438 | 2 | [TD-TC-000438.step2.totals.json line 5](../run_set_24_11_mastercard/test_data/TD-TC-000438.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00001500, grand total 00000000` | The totals do not match the transactions of the flow |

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

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." ([ATL105 text line 3729](../specifications/ATL105/docs/specs/extracted_text_new.txt#L3729))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total." ([ATL105 text line 3731](../specifications/ATL105/docs/specs/extracted_text_new.txt#L3731))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" ([ATL105 text line 3719](../specifications/ATL105/docs/specs/extracted_text_new.txt#L3719))
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))

**Test data excerpt - [TC-000437](#tc-000437), step 3, `TD-TC-000437.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d5"></a>

## Defect 5: Negative tests whose premise is not in ATL105 - the expected decline is not justified

**Priority:** High · **Kind:** Test case defect · **Test cases:** 3 shown (3 in the run) · **Defect id:** C-02 (BA review 19-11-2026 (Segment 108); also in 20-11 (21 test cases))

<details><summary>All 3 test cases of the run with this defect (click to expand)</summary>

[TC-000950](#tc-000950), [TC-000963](#tc-000963), [TC-000972](#tc-000972)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-000950](#tc-000950) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L950)) | `requires_review` | EMV Contact Chip Purchase/Capture NFC Payment Tokenization Data Segment omitted where requires it → declined | NFC Payment Tokenization Data Segment (segment 123) omitted where p.688 requires it | [TD-TC-000950.json](../run_set_24_11_mastercard/test_data/TD-TC-000950.json) |
| [TC-000963](#tc-000963) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L963)) | `requires_review` | Chip Fallback Purchase/Capture EMV Request Data Segment omitted where requires it → declined | EMV Request Data Segment (segment 130) omitted where p.162 requires it | [TD-TC-000963.json](../run_set_24_11_mastercard/test_data/TD-TC-000963.json) |
| [TC-000972](#tc-000972) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L972)) | `requires_review` | Magnetic Stripe Purchase/Capture EMV Request Data Segment omitted where requires it → declined | EMV Request Data Segment (segment 130) omitted where p.142 requires it | [TD-TC-000972.json](../run_set_24_11_mastercard/test_data/TD-TC-000972.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-000950 | - | test case record [test_cases.jsonl line 950](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L950) → `test_objective` | `test_objective` = `NFC Payment Tokenization Data Segment (segment 123) omitted where p.688 requires it`; expected Response Code `1`; `spec_basis[0]` = p.688: "Payment tokens must not have the same value as a cardholder PAN." | The rule this negative test claims to break is not in ATL105 |
| TC-000963 | - | test case record [test_cases.jsonl line 963](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L963) → `test_objective` | `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.162 requires it`; expected Response Code `1`; `spec_basis[0]` = p.162: "Regardless, a Fallback will occur whenever an EMV Certified solution cannot read or obtain a viable matching AID." | The rule this negative test claims to break is not in ATL105 |
| TC-000972 | - | test case record [test_cases.jsonl line 972](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L972) → `test_objective` | `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.142 requires it`; expected Response Code `1`; `spec_basis[0]` = p.142: "F allback A llow ed?" | The rule this negative test claims to break is not in ATL105 |

### Expected behavior

- Remove the test or rewrite it around a rule ATL105 states.

### Why this is a defect

- PDF p.688 (printed Appendix O-1) does not mention NFC Payment Tokenization Data Segment at all. The test case's own citation for p.688 (spec_basis, ATL105) reads "Payment tokens must not have the same value as a cardholder PAN." - it says nothing about NFC Payment Tokenization Data Segment. Section 11.1 lists Segment 123 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.
- PDF p.162 (printed 10-83) does not mention EMV Request Data Segment at all. The test case's own citation for p.162 (spec_basis, ATL105) reads "Regardless, a Fallback will occur whenever an EMV Certified solution cannot read or obtain a viable matching AID." - it says nothing about EMV Request Data Segment. Section 11.1 lists Segment 130 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.
- PDF p.142 (printed 10-63) does not mention EMV Request Data Segment at all. The test case's own citation for p.142 (spec_basis, from the Fiserv EMV guide, not ATL105) reads "F allback A llow ed?" - it says nothing about EMV Request Data Segment. Section 11.1 lists Segment 130 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.

**BA explanation:** "A negative test must break a rule ATL105 states. These tests send a field ATL105 makes Required whenever its segment is sent (Payment Tender Type in Segment 108, Service Level in Segment 102), call a supported transaction 'not supported' (Mail/Phone Reversal), or leave out a conditional segment that the cited page does not require - and the pages they cite are about something else."

### Acceptance criteria

- Cite the ATL105 rule the test breaks, word for word on the cited page - or remove the test.
- A 'field sent where the spec forbids it' test names the rule that forbids the field; a 'segment omitted' test uses a scenario where ATL105 requires the segment.
- A regression check fails negative tests whose premise is contradicted by Section 11.1 / 12.x.

**Specification reference (ATL105, word for word):**

- Section 11.1 Financial Transactions (Data Section No. 3), PDF p.168 (printed 11-5): "123 NFC Payment Tokenization Data Segment 186 C Contains data needed to process NFC tokenized transactions." ([ATL105 text line 7987](../specifications/ATL105/docs/specs/extracted_text_new.txt#L7987))
- Section 11.1 Financial Transactions (Data Section No. 3), PDF p.168 (printed 11-5): "All Financial Transaction Requests contain none, one, or more of the following data segments in Field Nos. 4–9." ([ATL105 text line 7950](../specifications/ATL105/docs/specs/extracted_text_new.txt#L7950))

**Test data excerpt - [TC-000950](#tc-000950), step 1, `TD-TC-000950.json` (selected fields, actual then expected):**

```jsonc
// actual - line 2
"EMV Financial Transaction Request": {
// expected
"EMV Financial Transaction Request": {  // C-02: no change to the request - what must change is the test (its premise and the expected decline); see the finding
```

<a id="d6"></a>

## Defect 6: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready

**Priority:** High · **Kind:** Awaiting client input / run-time value · **Test cases:** 18 shown (972 in the run) · **Defect id:** I-01 (also in 20-11 (1,478 test cases))

<details><summary>All 972 test cases of the run with this defect (click to expand)</summary>

[TC-000001](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L1), [TC-000002](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L2), [TC-000003](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L3), [TC-000004](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L4), [TC-000005](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L5), [TC-000006](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L6), [TC-000007](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L7), [TC-000008](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L8), [TC-000009](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L9), [TC-000010](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L10), [TC-000011](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L11), [TC-000012](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L12), [TC-000013](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L13), [TC-000014](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L14), [TC-000015](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L15), [TC-000016](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L16), [TC-000017](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L17), [TC-000018](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L18), [TC-000019](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L19), [TC-000020](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L20), [TC-000021](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L21), [TC-000022](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L22), [TC-000023](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L23), [TC-000024](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L24), [TC-000025](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L25), [TC-000026](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L26), [TC-000027](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L27), [TC-000028](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L28), [TC-000029](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L29), [TC-000030](#tc-000030), [TC-000031](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L31), [TC-000032](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L32), [TC-000033](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L33), [TC-000034](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L34), [TC-000035](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L35), [TC-000036](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L36), [TC-000037](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L37), [TC-000038](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L38), [TC-000039](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L39), [TC-000040](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L40), [TC-000041](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L41), [TC-000042](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L42), [TC-000043](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L43), [TC-000044](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L44), [TC-000045](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L45), [TC-000046](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L46), [TC-000047](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L47), [TC-000048](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L48), [TC-000049](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L49), [TC-000050](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L50), [TC-000051](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L51), [TC-000052](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L52), [TC-000053](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L53), [TC-000054](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L54), [TC-000055](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L55), [TC-000056](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L56), [TC-000057](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L57), [TC-000058](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L58), [TC-000059](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L59), [TC-000060](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L60), [TC-000061](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L61), [TC-000062](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L62), [TC-000063](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L63), [TC-000064](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L64), [TC-000065](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L65), [TC-000066](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L66), [TC-000067](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L67), [TC-000068](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L68), [TC-000069](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L69), [TC-000070](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L70), [TC-000071](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L71), [TC-000072](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L72), [TC-000073](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L73), [TC-000074](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L74), [TC-000075](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L75), [TC-000076](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L76), [TC-000077](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L77), [TC-000078](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L78), [TC-000079](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L79), [TC-000080](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L80), [TC-000081](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L81), [TC-000082](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L82), [TC-000083](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L83), [TC-000084](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L84), [TC-000085](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L85), [TC-000086](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L86), [TC-000087](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L87), [TC-000088](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L88), [TC-000089](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L89), [TC-000090](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L90), [TC-000091](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L91), [TC-000092](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L92), [TC-000093](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L93), [TC-000094](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L94), [TC-000095](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L95), [TC-000096](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L96), [TC-000097](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L97), [TC-000098](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L98), [TC-000099](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L99), [TC-000100](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L100), [TC-000101](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L101), [TC-000102](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L102), [TC-000103](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L103), [TC-000104](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L104), [TC-000105](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L105), [TC-000106](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L106), [TC-000107](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L107), [TC-000108](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L108), [TC-000109](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L109), [TC-000110](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L110), [TC-000111](#tc-000111), [TC-000112](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L112), [TC-000113](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L113), [TC-000114](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L114), [TC-000115](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L115), [TC-000116](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L116), [TC-000117](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L117), [TC-000118](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L118), [TC-000119](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L119), [TC-000120](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L120), [TC-000121](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L121), [TC-000122](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L122), [TC-000123](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L123), [TC-000124](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L124), [TC-000125](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L125), [TC-000126](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L126), [TC-000127](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L127), [TC-000128](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L128), [TC-000129](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L129), [TC-000130](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L130), [TC-000131](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L131), [TC-000132](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L132), [TC-000133](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L133), [TC-000134](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L134), [TC-000135](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L135), [TC-000136](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L136), [TC-000137](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L137), [TC-000138](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L138), [TC-000139](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L139), [TC-000140](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L140), [TC-000141](#tc-000141), [TC-000142](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L142), [TC-000143](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L143), [TC-000144](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L144), [TC-000145](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L145), [TC-000146](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L146), [TC-000147](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L147), [TC-000148](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L148), [TC-000149](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L149), [TC-000150](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L150), [TC-000151](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L151), [TC-000152](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L152), [TC-000153](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L153), [TC-000154](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L154), [TC-000155](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L155), [TC-000156](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L156), [TC-000157](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L157), [TC-000158](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L158), [TC-000159](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L159), [TC-000160](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L160), [TC-000161](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L161), [TC-000162](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L162), [TC-000163](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L163), [TC-000164](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L164), [TC-000165](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L165), [TC-000166](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L166), [TC-000167](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L167), [TC-000168](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L168), [TC-000169](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L169), [TC-000170](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L170), [TC-000171](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L171), [TC-000172](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L172), [TC-000173](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L173), [TC-000174](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L174), [TC-000175](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L175), [TC-000176](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L176), [TC-000177](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L177), [TC-000178](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L178), [TC-000179](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L179), [TC-000180](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L180), [TC-000181](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L181), [TC-000182](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L182), [TC-000183](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L183), [TC-000184](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L184), [TC-000185](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L185), [TC-000186](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L186), [TC-000187](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L187), [TC-000188](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L188), [TC-000189](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L189), [TC-000190](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L190), [TC-000191](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L191), [TC-000192](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L192), [TC-000193](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L193), [TC-000194](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L194), [TC-000195](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L195), [TC-000196](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L196), [TC-000197](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L197), [TC-000198](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L198), [TC-000199](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L199), [TC-000200](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L200), [TC-000201](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L201), [TC-000202](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L202), [TC-000203](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L203), [TC-000204](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L204), [TC-000205](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L205), [TC-000206](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L206), [TC-000207](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L207), [TC-000208](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L208), [TC-000209](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L209), [TC-000210](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L210), [TC-000211](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L211), [TC-000212](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L212), [TC-000213](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L213), [TC-000214](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L214), [TC-000215](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L215), [TC-000216](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L216), [TC-000217](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L217), [TC-000218](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L218), [TC-000219](#tc-000219), [TC-000220](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L220), [TC-000221](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L221), [TC-000222](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L222), [TC-000223](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L223), [TC-000224](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L224), [TC-000225](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L225), [TC-000226](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L226), [TC-000227](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L227), [TC-000228](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L228), [TC-000229](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L229), [TC-000230](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L230), [TC-000231](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L231), [TC-000232](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L232), [TC-000233](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L233), [TC-000234](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L234), [TC-000235](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L235), [TC-000236](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L236), [TC-000237](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L237), [TC-000238](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L238), [TC-000239](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L239), [TC-000240](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L240), [TC-000241](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L241), [TC-000242](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L242), [TC-000243](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L243), [TC-000244](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L244), [TC-000245](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L245), [TC-000246](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L246), [TC-000247](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L247), [TC-000248](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L248), [TC-000249](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L249), [TC-000250](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L250) and 722 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-000219](#tc-000219) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L219)) | `requires_review` | Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-000219.step1.purchase.json](../run_set_24_11_mastercard/test_data/TD-TC-000219.step1.purchase.json), [TD-TC-000219.step2.reversal.json](../run_set_24_11_mastercard/test_data/TD-TC-000219.step2.reversal.json) |
| [TC-000271](#tc-000271) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L271)) | `requires_review` | Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-000271.step1.purchase.json](../run_set_24_11_mastercard/test_data/TD-TC-000271.step1.purchase.json), [TD-TC-000271.step2.reversal.json](../run_set_24_11_mastercard/test_data/TD-TC-000271.step2.reversal.json) |
| [TC-000949](#tc-000949) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L949)) | `needs_client_input` | EMV Contact Chip Authorization Only Required field EMV Chip Data Length sent empty → declined | Required field EMV Chip Data Length sent empty | [TD-TC-000949.json](../run_set_24_11_mastercard/test_data/TD-TC-000949.json) |
| [TC-000952](#tc-000952) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L952)) | `needs_client_input` | SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined | Required field Prompt Code omitted | [TD-TC-000952.json](../run_set_24_11_mastercard/test_data/TD-TC-000952.json) |
| [TC-000954](#tc-000954) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L954)) | `needs_client_input` | SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Product Code contains a character outside its character type (N) → declined | Product Code contains a character outside its character type (N) | [TD-TC-000954.json](../run_set_24_11_mastercard/test_data/TD-TC-000954.json) |
| [TC-000030](#tc-000030) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L30)) | `needs_client_input` | EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | Valid flow: Purchase/Capture partially approved -> Purchase Reversal for the approved amount | [TD-TC-000030.step1.purchase.json](../run_set_24_11_mastercard/test_data/TD-TC-000030.step1.purchase.json), [TD-TC-000030.step2.void.json](../run_set_24_11_mastercard/test_data/TD-TC-000030.step2.void.json) |
| [TC-000437](#tc-000437) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L437)) | `requires_review` | EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-000437.step1.auth-only.json](../run_set_24_11_mastercard/test_data/TD-TC-000437.step1.auth-only.json), [TD-TC-000437.step2.completion.json](../run_set_24_11_mastercard/test_data/TD-TC-000437.step2.completion.json), [TD-TC-000437.step3.totals.json](../run_set_24_11_mastercard/test_data/TD-TC-000437.step3.totals.json) |
| [TC-000459](#tc-000459) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L459)) | `requires_review` | EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-000459.step1.auth-only.json](../run_set_24_11_mastercard/test_data/TD-TC-000459.step1.auth-only.json), [TD-TC-000459.step2.completion.json](../run_set_24_11_mastercard/test_data/TD-TC-000459.step2.completion.json), [TD-TC-000459.step3.totals.json](../run_set_24_11_mastercard/test_data/TD-TC-000459.step3.totals.json) |
| [TC-000950](#tc-000950) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L950)) | `requires_review` | EMV Contact Chip Purchase/Capture NFC Payment Tokenization Data Segment omitted where requires it → declined | NFC Payment Tokenization Data Segment (segment 123) omitted where p.688 requires it | [TD-TC-000950.json](../run_set_24_11_mastercard/test_data/TD-TC-000950.json) |
| [TC-000963](#tc-000963) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L963)) | `requires_review` | Chip Fallback Purchase/Capture EMV Request Data Segment omitted where requires it → declined | EMV Request Data Segment (segment 130) omitted where p.162 requires it | [TD-TC-000963.json](../run_set_24_11_mastercard/test_data/TD-TC-000963.json) |
| [TC-000141](#tc-000141) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L141)) | `needs_client_input` | Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | Valid flow: Purchase/Capture partially approved -> Purchase Reversal for the approved amount | [TD-TC-000141.step1.purchase.json](../run_set_24_11_mastercard/test_data/TD-TC-000141.step1.purchase.json), [TD-TC-000141.step2.void.json](../run_set_24_11_mastercard/test_data/TD-TC-000141.step2.void.json) |
| [TC-000343](#tc-000343) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L343)) | `needs_client_input` | Credential on File Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved | Response / oracle check: Purchase/Capture sending Merchant Supplementary Data -> Merchant Advice Code returned | [TD-TC-000343.json](../run_set_24_11_mastercard/test_data/TD-TC-000343.json) |
| + 6 more: [TC-000438](#tc-000438), [TC-000972](#tc-000972), [TC-000973](#tc-000973), [TC-000586](#tc-000586), [TC-000111](#tc-000111), [TC-000633](#tc-000633) | | | | |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-000219 | - | [TD-TC-000219.step1.purchase.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000219.step1.purchase.json#L9), [TD-TC-000219.step2.reversal.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000219.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-000271 | - | [TD-TC-000271.step1.purchase.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000271.step1.purchase.json#L9), [TD-TC-000271.step2.reversal.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000271.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-000949 | - | [TD-TC-000949.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000949.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-000952 | - | [TD-TC-000952.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000952.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `VZ15598162001` | The Terminal Identifier is a placeholder |
| TC-000954 | - | [TD-TC-000954.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000954.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `KC47645707001` | The Terminal Identifier is a placeholder |
| TC-000030 | - | [TD-TC-000030.step1.purchase.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000030.step1.purchase.json#L9), [TD-TC-000030.step2.void.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000030.step2.void.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-000437 | - | [TD-TC-000437.step1.auth-only.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000437.step1.auth-only.json#L9), [TD-TC-000437.step2.completion.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000437.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-000459 | - | [TD-TC-000459.step1.auth-only.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000459.step1.auth-only.json#L9), [TD-TC-000459.step2.completion.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000459.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-000950 | - | [TD-TC-000950.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000950.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-000963 | - | [TD-TC-000963.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000963.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-000141 | - | [TD-TC-000141.step1.purchase.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000141.step1.purchase.json#L9), [TD-TC-000141.step2.void.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000141.step2.void.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-000343 | - | [TD-TC-000343.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000343.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-000438 | - | [TD-TC-000438.step1.auth-only.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000438.step1.auth-only.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-000972 | - | [TD-TC-000972.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000972.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-000973 | - | [TD-TC-000973.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000973.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-000586 | - | [TD-TC-000586.step1.moto-auth-only.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000586.step1.moto-auth-only.json#L9), [TD-TC-000586.step2.completion.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000586.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-000111 | - | [TD-TC-000111.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000111.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-000633 | - | [TD-TC-000633.step1.return.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000633.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |

### Expected behavior

- Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.

### Why it matters

- The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.
- The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'VZ15598162001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '15' = Hawaii (HI), United States.
- The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'KC47645707001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '47' = Tennessee (TN), United States.

**BA explanation:** "Every request uses a made-up terminal. BUYPASS only accepts terminals it has set up, so these tests cannot run until the real Terminal ID is supplied - and they should not be 'ready' until then."

### Acceptance criteria

- Client / BUYPASS supply the real Terminal Identifier of the merchant's terminal; every step uses it and the Segment 100 length is recalculated.
- A test case with a placeholder terminal has a status other than 'ready'.
- A regression check flags 'ready' test cases whose merchant is a placeholder.

**Specification reference (ATL105, word for word):**

- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "The Terminal Identifier must be assigned by and set up at BUYPASS." ([ATL105 text line 23795](../specifications/ATL105/docs/specs/extracted_text_new.txt#L23795))
- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "State Code (Pos. Nos. 3–4) Any valid 2-character State Code (ANSI® Code)." ([ATL105 text line 23816](../specifications/ATL105/docs/specs/extracted_text_new.txt#L23816))
- Appendix D. Valid State Codes, PDF p.515 (printed Appendix D-2): "Oregon OR 41" ([ATL105 text line 28244](../specifications/ATL105/docs/specs/extracted_text_new.txt#L28244))
- Appendix D. Valid State Codes, PDF p.514 (printed Appendix D-1): "Hawaii HI 15" ([ATL105 text line 28203](../specifications/ATL105/docs/specs/extracted_text_new.txt#L28203))
- Appendix D. Valid State Codes, PDF p.516 (printed Appendix D-3): "Tennessee TN 47" ([ATL105 text line 28264](../specifications/ATL105/docs/specs/extracted_text_new.txt#L28264))

**Test data excerpt - [TC-000219](#tc-000219), step 1, `TD-TC-000219.step1.purchase.json` (selected fields, actual then expected):**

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

<a id="d7"></a>

## Defect 7: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)

**Priority:** High · **Kind:** Test data defect · **Test cases:** 4 shown (14 in the run) · **Defect id:** D-11 (also in 20-11 (3 test cases))

<details><summary>All 14 test cases of the run with this defect (click to expand)</summary>

[TC-000030](#tc-000030), [TC-000084](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L84), [TC-000141](#tc-000141), [TC-000343](#tc-000343), [TC-000438](#tc-000438), [TC-000460](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L460), [TC-000484](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L484), [TC-000503](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L503), [TC-000522](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L522), [TC-000541](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L541), [TC-000561](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L561), [TC-000580](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L580), [TC-000594](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L594), [TC-000624](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L624)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-000030](#tc-000030) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L30)) | `needs_client_input` | EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | Valid flow: Purchase/Capture partially approved -> Purchase Reversal for the approved amount | [TD-TC-000030.step1.purchase.json](../run_set_24_11_mastercard/test_data/TD-TC-000030.step1.purchase.json), [TD-TC-000030.step2.void.json](../run_set_24_11_mastercard/test_data/TD-TC-000030.step2.void.json) |
| [TC-000141](#tc-000141) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L141)) | `needs_client_input` | Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | Valid flow: Purchase/Capture partially approved -> Purchase Reversal for the approved amount | [TD-TC-000141.step1.purchase.json](../run_set_24_11_mastercard/test_data/TD-TC-000141.step1.purchase.json), [TD-TC-000141.step2.void.json](../run_set_24_11_mastercard/test_data/TD-TC-000141.step2.void.json) |
| [TC-000343](#tc-000343) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L343)) | `needs_client_input` | Credential on File Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved | Response / oracle check: Purchase/Capture sending Merchant Supplementary Data -> Merchant Advice Code returned | [TD-TC-000343.json](../run_set_24_11_mastercard/test_data/TD-TC-000343.json) |
| [TC-000438](#tc-000438) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L438)) | `requires_review` | EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-000438.step1.auth-only.json](../run_set_24_11_mastercard/test_data/TD-TC-000438.step1.auth-only.json), [TD-TC-000438.step2.totals.json](../run_set_24_11_mastercard/test_data/TD-TC-000438.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-000030 | 2 | TD-TC-000030.step2.void.json | `(absent)` | The EMV Request Data Segment (130) is missing |
| TC-000141 | 2 | [TD-TC-000141.step2.void.json line 27](../run_set_24_11_mastercard/test_data/TD-TC-000141.step2.void.json#L27) → `Variable Information Data Segment → VariableInformationSection[0]` | `021` | Table 005 value is not valid |
| TC-000343 | 1 | [TD-TC-000343.json line 27](../run_set_24_11_mastercard/test_data/TD-TC-000343.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049, 056` | The Credential on File indicators are missing |
| TC-000438 | 2 | [TD-TC-000438.step2.totals.json line 20](../run_set_24_11_mastercard/test_data/TD-TC-000438.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `AO  ` | Card Label (Totals) is not valid |

### Expected behavior

- Add Segment 130 with the EMV chip data.
- 021
- Add Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M').
- A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.

### Why this is a defect

- Table 005 entry mode '05' is a chip read, and Segment 130 is required for all EMV financial transactions.
- '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90).
- Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M').
- 'AO  ' is not the CC bucket of a MasterCard Credit card.

### Acceptance criteria

- Correct the value as stated in the finding.

**Specification reference (ATL105, word for word):**

- Section 11.8.1 EMV Financial Transaction Request, PDF p.206 (printed 11-43): "This segment is the only segment required for all EMV financial transactions." ([ATL105 text line 10468](../specifications/ATL105/docs/specs/extracted_text_new.txt#L10468))
- Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005), PDF p.555 (printed Appendix I-6): "Point-of-Service Entry Mode Information" ([ATL105 text line 29811](../specifications/ATL105/docs/specs/extracted_text_new.txt#L29811))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "02 Magnetic stripe read with partial track data" ([ATL105 text line 34754](../specifications/ATL105/docs/specs/extracted_text_new.txt#L34754))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.639 (printed Appendix J-2): "1 PIN entry capability (including both EMV Contact and Contactless)" ([ATL105 text line 34804](../specifications/ATL105/docs/specs/extracted_text_new.txt#L34804))
- Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08, PDF p.575 (printed Appendix I-26): "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." ([ATL105 text line 30662](../specifications/ATL105/docs/specs/extracted_text_new.txt#L30662))
- Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02, PDF p.589 (printed Appendix I-40): "This field is required for all subsequent Credential on File transactions." ([ATL105 text line 31460](../specifications/ATL105/docs/specs/extracted_text_new.txt#L31460))
- Section 10.13.2.4.2 Stored Credential Use Cases, PDF p.144 (printed 10-65): "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." ([ATL105 text line 6708](../specifications/ATL105/docs/specs/extracted_text_new.txt#L6708))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "10 Credential on file" ([ATL105 text line 34760](../specifications/ATL105/docs/specs/extracted_text_new.txt#L34760))
- Element 13 Card Label (Chapter 13), PDF p.372 (printed 13-32): "Fixed length of four alphanumeric characters; left-aligned and space-filled" ([ATL105 text line 21792](../specifications/ATL105/docs/specs/extracted_text_new.txt#L21792))
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))

**Test data excerpt - [TC-000343](#tc-000343), step 1, `TD-TC-000343.json` (selected fields, actual then expected):**

```jsonc
// actual - line 27
"Variable Information Data Segment": {
// expected
"Variable Information Data Segment": {  // D-11: Add Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M').
```

<a id="d8"></a>

## Defect 8: Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply

**Priority:** High · **Kind:** Test data defect · **Test cases:** 2 shown (15 in the run) · **Defect id:** D-02 (new in this run (0 test cases in 20-11))

<details><summary>All 15 test cases of the run with this defect (click to expand)</summary>

[TC-000030](#tc-000030), [TC-000040](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L40), [TC-000078](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L78), [TC-000084](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L84), [TC-000141](#tc-000141), [TC-000151](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L151), [TC-000186](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L186), [TC-000196](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L196), [TC-000231](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L231), [TC-000241](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L241), [TC-000281](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L281), [TC-000291](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L291), [TC-000329](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L329), [TC-000374](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L374), [TC-000384](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L384)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-000030](#tc-000030) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L30)) | `needs_client_input` | EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | Valid flow: Purchase/Capture partially approved -> Purchase Reversal for the approved amount | [TD-TC-000030.step1.purchase.json](../run_set_24_11_mastercard/test_data/TD-TC-000030.step1.purchase.json), [TD-TC-000030.step2.void.json](../run_set_24_11_mastercard/test_data/TD-TC-000030.step2.void.json) |
| [TC-000141](#tc-000141) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L141)) | `needs_client_input` | Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | Valid flow: Purchase/Capture partially approved -> Purchase Reversal for the approved amount | [TD-TC-000141.step1.purchase.json](../run_set_24_11_mastercard/test_data/TD-TC-000141.step1.purchase.json), [TD-TC-000141.step2.void.json](../run_set_24_11_mastercard/test_data/TD-TC-000141.step2.void.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-000030 | 2 | [TD-TC-000030.step2.void.json line 23](../run_set_24_11_mastercard/test_data/TD-TC-000030.step2.void.json#L23) → `Standard Message Data Segment → ApprovalNumber` | `Z8SPSX` | Approval Number is not valid |
| TC-000141 | 2 | [TD-TC-000141.step2.void.json line 23](../run_set_24_11_mastercard/test_data/TD-TC-000141.step2.void.json#L23) → `Standard Message Data Segment → ApprovalNumber` | `EKP3ZN` | Approval Number is not valid |

### Expected behavior

- A value that meets: Not sent on a purchase.

### Why this is a defect

- Note: test_data_meta/TD-TC-000030.step2.void.meta.json declares ApprovalNumber as a runtime_link stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). 'Z8SPSX' is sent on a purchase, which makes it preauthorized, so BUYPASS does not go out for authorization.

### Acceptance criteria

- Send only the conditional fields whose condition holds: no Approval Number / Local Date and Time on a new authorization, a real DUKPT KSN + PIN block (32-36 characters) or nothing in Element 33, no fuel or pump data outside petroleum.

**Specification reference (ATL105, word for word):**

- Element 5 Approval Number (Chapter 13), PDF p.368 (printed 13-28): "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ([ATL105 text line 21570](../specifications/ATL105/docs/specs/extracted_text_new.txt#L21570))

**Test data excerpt - [TC-000030](#tc-000030), step 2, `TD-TC-000030.step2.void.json` (selected fields, actual then expected):**

```jsonc
// actual - line 23
"ApprovalNumber": "Z8SPSX",
// expected
"ApprovalNumber": "Z8SPSX",  // D-02: A value that meets: Not sent on a purchase.
```

<a id="d9"></a>

## Defect 9: Sequence Number used twice for new transactions on the same terminal

**Priority:** High · **Kind:** Test data defect · **Test cases:** 2 shown (8 in the run) · **Defect id:** D-10 (new in this run (0 test cases in 20-11))

<details><summary>All 8 test cases of the run with this defect (click to expand)</summary>

[TC-000030](#tc-000030), [TC-000084](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L84), [TC-000141](#tc-000141), [TC-000186](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L186), [TC-000231](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L231), [TC-000281](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L281), [TC-000329](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L329), [TC-000374](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L374)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-000030](#tc-000030) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L30)) | `needs_client_input` | EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | Valid flow: Purchase/Capture partially approved -> Purchase Reversal for the approved amount | [TD-TC-000030.step1.purchase.json](../run_set_24_11_mastercard/test_data/TD-TC-000030.step1.purchase.json), [TD-TC-000030.step2.void.json](../run_set_24_11_mastercard/test_data/TD-TC-000030.step2.void.json) |
| [TC-000141](#tc-000141) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L141)) | `needs_client_input` | Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | Valid flow: Purchase/Capture partially approved -> Purchase Reversal for the approved amount | [TD-TC-000141.step1.purchase.json](../run_set_24_11_mastercard/test_data/TD-TC-000141.step1.purchase.json), [TD-TC-000141.step2.void.json](../run_set_24_11_mastercard/test_data/TD-TC-000141.step2.void.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-000030 | 2 | [TD-TC-000030.step2.void.json line 22](../run_set_24_11_mastercard/test_data/TD-TC-000030.step2.void.json#L22) → `Standard Message Data Segment → SequenceNumber` | `000301` | Sequence Number 000301 is also used by TC-000030 step 1 |
| TC-000141 | 2 | [TD-TC-000141.step2.void.json line 22](../run_set_24_11_mastercard/test_data/TD-TC-000141.step2.void.json#L22) → `Standard Message Data Segment → SequenceNumber` | `001411` | Sequence Number 001411 is also used by TC-000141 step 1 |

### Expected behavior

- A unique Sequence Number per new transaction.

### Why this is a defect

- Two new transactions on terminal JX41894821001 carry Sequence Number 000301.

### Acceptance criteria

- Allocate a unique Sequence Number per new transaction and terminal.

**Specification reference (ATL105, word for word):**

- Element 86 Sequence Number (Chapter 13), PDF p.409 (printed 13-69): "Each transaction has a unique Sequence Number." ([ATL105 text line 23456](../specifications/ATL105/docs/specs/extracted_text_new.txt#L23456))

**Test data excerpt - [TC-000030](#tc-000030), step 2, `TD-TC-000030.step2.void.json` (selected fields, actual then expected):**

```jsonc
// actual - line 22
"SequenceNumber": "000301",
// expected
"SequenceNumber": "000301",  // D-10: A unique Sequence Number per new transaction.
```

<a id="d10"></a>

## Defect 10: Same request as another test case but a different expected result

**Priority:** High · **Kind:** Test case defect · **Test cases:** 2 shown (2 in the run) · **Defect id:** C-01 (new in this run (0 test cases in 20-11))

<details><summary>All 2 test cases of the run with this defect (click to expand)</summary>

[TC-000963](#tc-000963), [TC-000972](#tc-000972)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-000963](#tc-000963) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L963)) | `requires_review` | Chip Fallback Purchase/Capture EMV Request Data Segment omitted where requires it → declined | EMV Request Data Segment (segment 130) omitted where p.162 requires it | [TD-TC-000963.json](../run_set_24_11_mastercard/test_data/TD-TC-000963.json) |
| [TC-000972](#tc-000972) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L972)) | `requires_review` | Magnetic Stripe Purchase/Capture EMV Request Data Segment omitted where requires it → declined | EMV Request Data Segment (segment 130) omitted where p.142 requires it | [TD-TC-000972.json](../run_set_24_11_mastercard/test_data/TD-TC-000972.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-000963 | 1 | TD-TC-000963.json vs TD-TC-000248.json | `expected 1 vs 0` | Same request as TC-000248 (BR1_TS6_TC2) |
| TC-000972 | 1 | TD-TC-000972.json vs TD-TC-000110.json | `expected 1 vs 0` | Same request as TC-000110 (BR1_TS3_TC4) |

### Expected behavior

- Make the request of the decline test different (decline test card, amount or simulator rule).

### Why this is a defect

- Apart from the Sequence Number the message is identical to TC-000248 (all segments compared). TC-000248 expects 0; this test expects 1.

### Acceptance criteria

- Give the decline test its own trigger (decline test card / amount / simulator rule) so its request differs.

<a id="d11"></a>

## Defect 11: Positive boundary test: the value is not at the documented limit or is not a valid value

**Priority:** High · **Kind:** Test data defect · **Test cases:** 1 shown (1 in the run) · **Defect id:** D-15 (also in 20-11 (2 test cases))

<details><summary>All 1 test cases of the run with this defect (click to expand)</summary>

[TC-000973](#tc-000973)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-000973](#tc-000973) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L973)) | `needs_client_input` | EMV Contact Chip Balance Inquiry Information Byte exactly at its documented maximum length (1 bytes) is accepted → approved | Information Byte exactly at its documented maximum length (1 bytes) is accepted | [TD-TC-000973.json](../run_set_24_11_mastercard/test_data/TD-TC-000973.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-000973 | 1 | [TD-TC-000973.json line 8](../run_set_24_11_mastercard/test_data/TD-TC-000973.json#L8) → `Standard Message Data Segment → InformationByte` | `A` | Information Byte is not valid |

### Expected behavior

- A value that meets: 1 character: 'A' = not a valid code.

### Why this is a defect

- 'A' is not a valid Information Byte (?, 0 or 1).

### Acceptance criteria

- Send a valid value of exactly the documented maximum length; if no such value can be approved (a MasterCard card number is 16 digits, not 24), drop the positive boundary test.

**Specification reference (ATL105, word for word):**

- Element 44 Information Byte (Chapter 13), PDF p.386 (printed 13-46): "0 Single-message transmission" ([ATL105 text line 22405](../specifications/ATL105/docs/specs/extracted_text_new.txt#L22405))

**Test data excerpt - [TC-000973](#tc-000973), step 1, `TD-TC-000973.json` (selected fields, actual then expected):**

```jsonc
// actual - line 8
"InformationByte": "A",
// expected
"InformationByte": "A",  // D-15: A value that meets: 1 character: 'A' = not a valid code.
```

<a id="d12"></a>

## Defect 12: 'Different terminal' negative tests use a terminal BUYPASS does not know

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (49 in the run) · **Defect id:** C-07 (also in 20-11 (49 test cases))

<details><summary>All 49 test cases of the run with this defect (click to expand)</summary>

[TC-000021](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L21), [TC-000022](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L22), [TC-000074](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L74), [TC-000075](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L75), [TC-000131](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L131), [TC-000132](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L132), [TC-000176](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L176), [TC-000177](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L177), [TC-000220](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L220), [TC-000221](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L221), [TC-000272](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L272), [TC-000273](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L273), [TC-000320](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L320), [TC-000321](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L321), [TC-000365](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L365), [TC-000366](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L366), [TC-000394](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L394), [TC-000395](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L395), [TC-000409](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L409), [TC-000410](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L410), [TC-000423](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L423), [TC-000425](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L425), [TC-000445](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L445), [TC-000447](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L447), [TC-000471](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L471), [TC-000473](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L473), [TC-000490](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L490), [TC-000492](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L492), [TC-000509](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L509), [TC-000511](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L511), [TC-000528](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L528), [TC-000530](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L530), [TC-000548](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L548), [TC-000550](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L550), [TC-000567](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L567), [TC-000569](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L569), [TC-000585](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L585), [TC-000587](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L587), [TC-000615](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L615), [TC-000617](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L617), [TC-000629](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L629), [TC-000638](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L638), [TC-000647](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L647), [TC-000657](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L657), [TC-000665](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L665), [TC-000673](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L673), [TC-000681](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L681), [TC-000689](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L689), [TC-000948](#tc-000948)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-000948](#tc-000948) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L948)) | `ready` | EMV Contact Chip Balance Inquiry required Standard Message Data Segment omitted → declined | required segment 100 Standard Message Data Segment omitted | [TD-TC-000948.json](../run_set_24_11_mastercard/test_data/TD-TC-000948.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-000948 | 1 | [TD-TC-000948.json](../run_set_24_11_mastercard/test_data/TD-TC-000948.json) → `Standard Message Data Segment → TerminalIdentifier` | `None` | The 'different terminal' is a generated value not set up at BUYPASS |

### Expected behavior

- Use a second real terminal of the same merchant.

### Why it matters

- Step 1 uses the generated Terminal Identifier 'None' (method deliberate_violation_missing_segment). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.

**BA explanation:** "To prove that a follow-on from another device is declined, the other device must be a real terminal of the same merchant. With a made-up terminal the decline only proves that unknown terminals are rejected."

### Acceptance criteria

- The follow-on step uses a second real Terminal Identifier of the same merchant, assigned by BUYPASS.

**Specification reference (ATL105, word for word):**

- Element 102 Terminal Identifier (Chapter 13), PDF p.417 (printed 13-77): "The Terminal Identifier must be assigned by and set up at BUYPASS." ([ATL105 text line 23795](../specifications/ATL105/docs/specs/extracted_text_new.txt#L23795))
- Section 2.3.1 Time-out by Customer's Host/Controller/POS System, PDF p.40 (printed 2-5): "A TOR must be sent from the same device as the original financial transaction request that resulted in the TOR." ([ATL105 text line 2181](../specifications/ATL105/docs/specs/extracted_text_new.txt#L2181))

<a id="d13"></a>

## Defect 13: Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (10 in the run) · **Defect id:** S-05 (also in 20-11 (10 test cases))

<details><summary>All 10 test cases of the run with this defect (click to expand)</summary>

[TC-000586](#tc-000586), [TC-000587](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L587), [TC-000589](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L589), [TC-000593](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L593), [TC-000595](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L595), [TC-000616](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L616), [TC-000617](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L617), [TC-000619](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L619), [TC-000623](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L623), [TC-000625](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L625)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-000586](#tc-000586) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L586)) | `requires_review` | Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm) | Single rule broken: Mail/Phone Authorization Only -> Mail/Phone Purchase with Sequence Number not matching the original -> declined | [TD-TC-000586.step1.moto-auth-only.json](../run_set_24_11_mastercard/test_data/TD-TC-000586.step1.moto-auth-only.json), [TD-TC-000586.step2.completion.json](../run_set_24_11_mastercard/test_data/TD-TC-000586.step2.completion.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-000586 | 2 | [TD-TC-000586.step2.completion.json line 10](../run_set_24_11_mastercard/test_data/TD-TC-000586.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `6020` | Completion of a Mail/Phone Authorization Only: Transaction Type to confirm |

### Expected behavior

- Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0.

### Why it matters

- Step 2 completes the Mail/Phone Authorization Only (Transaction Type B) of step 1 with Prompt Code '6020' (Transaction Type 6 = Mail/Phone Purchase) and the Approval Number. Appendix G names a completion code only for POS (0 = point-of-sale purchase/preauthorized completion) and customer-activated (4) purchases; Element 5 says a Purchase Request carrying an Approval Number is preauthorized. ATL105 does not say which Transaction Type completes a Mail/Phone Authorization Only.

**BA explanation:** "The completion of a Mail/Phone Authorization Only is sent as a Mail/Phone Purchase (6) with the Approval Number. ATL105 names completion codes only for POS (0) and customer-activated (4) purchases, so BUYPASS must confirm the code before these tests can be trusted."

### Acceptance criteria

- BUYPASS confirms the Transaction Type that completes a Mail/Phone Authorization Only, and the tests use it.

**Specification reference (ATL105, word for word):**

- Appendix G. Valid Transaction Type Codes, PDF p.545 (printed Appendix G-1): "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ([ATL105 text line 29405](../specifications/ATL105/docs/specs/extracted_text_new.txt#L29405))
- Element 5 Approval Number (Chapter 13), PDF p.368 (printed 13-28): "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ([ATL105 text line 21570](../specifications/ATL105/docs/specs/extracted_text_new.txt#L21570))

**Test data excerpt - [TC-000586](#tc-000586), step 2, `TD-TC-000586.step2.completion.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // S-05: Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0.
```

<a id="d14"></a>

## Defect 14: EMV chip data is generated, not captured from a card or simulator

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 9 shown (282 in the run) · **Defect id:** I-04 (also in 20-11 (384 test cases))

<details><summary>All 282 test cases of the run with this defect (click to expand)</summary>

[TC-000001](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L1), [TC-000002](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L2), [TC-000003](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L3), [TC-000004](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L4), [TC-000005](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L5), [TC-000006](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L6), [TC-000007](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L7), [TC-000008](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L8), [TC-000009](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L9), [TC-000010](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L10), [TC-000011](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L11), [TC-000012](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L12), [TC-000013](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L13), [TC-000014](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L14), [TC-000015](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L15), [TC-000016](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L16), [TC-000017](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L17), [TC-000018](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L18), [TC-000019](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L19), [TC-000020](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L20), [TC-000021](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L21), [TC-000022](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L22), [TC-000023](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L23), [TC-000024](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L24), [TC-000025](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L25), [TC-000026](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L26), [TC-000027](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L27), [TC-000028](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L28), [TC-000029](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L29), [TC-000030](#tc-000030), [TC-000031](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L31), [TC-000032](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L32), [TC-000033](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L33), [TC-000034](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L34), [TC-000035](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L35), [TC-000036](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L36), [TC-000037](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L37), [TC-000038](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L38), [TC-000039](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L39), [TC-000040](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L40), [TC-000041](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L41), [TC-000042](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L42), [TC-000043](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L43), [TC-000044](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L44), [TC-000045](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L45), [TC-000046](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L46), [TC-000047](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L47), [TC-000048](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L48), [TC-000049](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L49), [TC-000050](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L50), [TC-000051](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L51), [TC-000052](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L52), [TC-000053](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L53), [TC-000054](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L54), [TC-000055](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L55), [TC-000056](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L56), [TC-000057](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L57), [TC-000058](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L58), [TC-000059](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L59), [TC-000060](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L60), [TC-000061](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L61), [TC-000062](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L62), [TC-000063](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L63), [TC-000064](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L64), [TC-000065](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L65), [TC-000066](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L66), [TC-000067](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L67), [TC-000068](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L68), [TC-000069](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L69), [TC-000070](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L70), [TC-000071](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L71), [TC-000072](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L72), [TC-000073](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L73), [TC-000074](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L74), [TC-000075](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L75), [TC-000076](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L76), [TC-000077](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L77), [TC-000078](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L78), [TC-000079](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L79), [TC-000080](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L80), [TC-000081](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L81), [TC-000082](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L82), [TC-000083](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L83), [TC-000084](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L84), [TC-000085](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L85), [TC-000086](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L86), [TC-000087](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L87), [TC-000088](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L88), [TC-000089](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L89), [TC-000090](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L90), [TC-000091](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L91), [TC-000092](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L92), [TC-000093](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L93), [TC-000094](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L94), [TC-000095](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L95), [TC-000096](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L96), [TC-000097](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L97), [TC-000098](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L98), [TC-000099](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L99), [TC-000100](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L100), [TC-000101](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L101), [TC-000102](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L102), [TC-000103](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L103), [TC-000104](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L104), [TC-000105](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L105), [TC-000106](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L106), [TC-000107](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L107), [TC-000420](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L420), [TC-000421](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L421), [TC-000422](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L422), [TC-000423](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L423), [TC-000424](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L424), [TC-000425](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L425), [TC-000426](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L426), [TC-000427](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L427), [TC-000428](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L428), [TC-000429](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L429), [TC-000430](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L430), [TC-000431](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L431), [TC-000432](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L432), [TC-000433](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L433), [TC-000434](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L434), [TC-000435](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L435), [TC-000436](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L436), [TC-000437](#tc-000437), [TC-000438](#tc-000438), [TC-000439](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L439), [TC-000440](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L440), [TC-000441](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L441), [TC-000442](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L442), [TC-000443](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L443), [TC-000444](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L444), [TC-000445](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L445), [TC-000446](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L446), [TC-000447](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L447), [TC-000448](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L448), [TC-000449](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L449), [TC-000450](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L450), [TC-000451](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L451), [TC-000452](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L452), [TC-000453](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L453), [TC-000454](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L454), [TC-000455](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L455), [TC-000456](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L456), [TC-000457](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L457), [TC-000458](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L458), [TC-000459](#tc-000459), [TC-000460](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L460), [TC-000461](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L461), [TC-000462](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L462), [TC-000463](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L463), [TC-000627](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L627), [TC-000628](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L628), [TC-000629](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L629), [TC-000630](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L630), [TC-000631](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L631), [TC-000632](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L632), [TC-000633](#tc-000633), [TC-000634](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L634), [TC-000635](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L635), [TC-000636](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L636), [TC-000637](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L637), [TC-000638](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L638), [TC-000639](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L639), [TC-000640](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L640), [TC-000641](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L641), [TC-000642](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L642), [TC-000643](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L643), [TC-000644](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L644), [TC-000695](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L695), [TC-000696](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L696), [TC-000697](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L697), [TC-000698](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L698), [TC-000699](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L699), [TC-000700](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L700), [TC-000701](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L701), [TC-000702](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L702), [TC-000721](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L721), [TC-000722](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L722), [TC-000723](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L723), [TC-000724](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L724), [TC-000736](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L736), [TC-000737](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L737), [TC-000738](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L738), [TC-000739](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L739), [TC-000750](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L750), [TC-000751](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L751), [TC-000752](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L752), [TC-000753](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L753), [TC-000754](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L754), [TC-000755](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L755), [TC-000756](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L756), [TC-000757](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L757), [TC-000758](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L758), [TC-000759](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L759), [TC-000760](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L760), [TC-000761](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L761), [TC-000787](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L787), [TC-000788](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L788), [TC-000789](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L789), [TC-000790](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L790), [TC-000801](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L801), [TC-000802](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L802), [TC-000808](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L808), [TC-000809](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L809), [TC-000810](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L810), [TC-000811](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L811), [TC-000812](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L812), [TC-000813](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L813), [TC-000814](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L814), [TC-000815](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L815), [TC-000816](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L816), [TC-000817](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L817), [TC-000818](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L818), [TC-000819](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L819), [TC-000820](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L820), [TC-000821](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L821), [TC-000822](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L822), [TC-000823](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L823), [TC-000824](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L824), [TC-000825](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L825), [TC-000826](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L826), [TC-000827](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L827), [TC-000855](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L855), [TC-000856](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L856), [TC-000857](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L857), [TC-000858](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L858), [TC-000859](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L859), [TC-000860](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L860), [TC-000861](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L861), [TC-000862](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L862), [TC-000863](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L863), [TC-000864](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L864), [TC-000865](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L865), [TC-000866](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L866), [TC-000867](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L867), [TC-000868](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L868), [TC-000869](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L869), [TC-000870](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L870), [TC-000871](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L871), [TC-000872](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L872), [TC-000873](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L873), [TC-000874](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L874), [TC-000875](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L875), [TC-000876](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L876), [TC-000908](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L908), [TC-000909](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L909), [TC-000910](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L910), [TC-000911](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L911), [TC-000912](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L912) and 32 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-000949](#tc-000949) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L949)) | `needs_client_input` | EMV Contact Chip Authorization Only Required field EMV Chip Data Length sent empty → declined | Required field EMV Chip Data Length sent empty | [TD-TC-000949.json](../run_set_24_11_mastercard/test_data/TD-TC-000949.json) |
| [TC-000954](#tc-000954) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L954)) | `needs_client_input` | SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Product Code contains a character outside its character type (N) → declined | Product Code contains a character outside its character type (N) | [TD-TC-000954.json](../run_set_24_11_mastercard/test_data/TD-TC-000954.json) |
| [TC-000030](#tc-000030) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L30)) | `needs_client_input` | EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | Valid flow: Purchase/Capture partially approved -> Purchase Reversal for the approved amount | [TD-TC-000030.step1.purchase.json](../run_set_24_11_mastercard/test_data/TD-TC-000030.step1.purchase.json), [TD-TC-000030.step2.void.json](../run_set_24_11_mastercard/test_data/TD-TC-000030.step2.void.json) |
| [TC-000437](#tc-000437) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L437)) | `requires_review` | EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-000437.step1.auth-only.json](../run_set_24_11_mastercard/test_data/TD-TC-000437.step1.auth-only.json), [TD-TC-000437.step2.completion.json](../run_set_24_11_mastercard/test_data/TD-TC-000437.step2.completion.json), [TD-TC-000437.step3.totals.json](../run_set_24_11_mastercard/test_data/TD-TC-000437.step3.totals.json) |
| [TC-000459](#tc-000459) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L459)) | `requires_review` | EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-000459.step1.auth-only.json](../run_set_24_11_mastercard/test_data/TD-TC-000459.step1.auth-only.json), [TD-TC-000459.step2.completion.json](../run_set_24_11_mastercard/test_data/TD-TC-000459.step2.completion.json), [TD-TC-000459.step3.totals.json](../run_set_24_11_mastercard/test_data/TD-TC-000459.step3.totals.json) |
| [TC-000950](#tc-000950) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L950)) | `requires_review` | EMV Contact Chip Purchase/Capture NFC Payment Tokenization Data Segment omitted where requires it → declined | NFC Payment Tokenization Data Segment (segment 123) omitted where p.688 requires it | [TD-TC-000950.json](../run_set_24_11_mastercard/test_data/TD-TC-000950.json) |
| [TC-000438](#tc-000438) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L438)) | `requires_review` | EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-000438.step1.auth-only.json](../run_set_24_11_mastercard/test_data/TD-TC-000438.step1.auth-only.json), [TD-TC-000438.step2.totals.json](../run_set_24_11_mastercard/test_data/TD-TC-000438.step2.totals.json) |
| [TC-000973](#tc-000973) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L973)) | `needs_client_input` | EMV Contact Chip Balance Inquiry Information Byte exactly at its documented maximum length (1 bytes) is accepted → approved | Information Byte exactly at its documented maximum length (1 bytes) is accepted | [TD-TC-000973.json](../run_set_24_11_mastercard/test_data/TD-TC-000973.json) |
| [TC-000633](#tc-000633) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L633)) | `requires_review` | EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-000633.step1.return.json](../run_set_24_11_mastercard/test_data/TD-TC-000633.step1.return.json), [TD-TC-000633.step2.totals.json](../run_set_24_11_mastercard/test_data/TD-TC-000633.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-000949 | - | [TD-TC-000949.json line 51](../run_set_24_11_mastercard/test_data/TD-TC-000949.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-000949 | - | [TD-TC-000949.json line 54](../run_set_24_11_mastercard/test_data/TD-TC-000949.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=50DC092FB9A07197, 9F36=5352, 9F37=88E727C8, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-000954 | - | [TD-TC-000954.json line 62](../run_set_24_11_mastercard/test_data/TD-TC-000954.json#L62) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-000954 | - | [TD-TC-000954.json line 65](../run_set_24_11_mastercard/test_data/TD-TC-000954.json#L65) → `EMV Request Data Segment → EMVChipData` | `9F26=9C429D5116F739E1, 9F36=1B76, 9F37=60F640EA, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-000030 | - | [TD-TC-000030.step1.purchase.json line 51](../run_set_24_11_mastercard/test_data/TD-TC-000030.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-000030 | - | [TD-TC-000030.step1.purchase.json line 54](../run_set_24_11_mastercard/test_data/TD-TC-000030.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=400819D4C28A2A7C, 9F36=201B, 9F37=CC965CC9, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-000437 | - | [TD-TC-000437.step1.auth-only.json line 51](../run_set_24_11_mastercard/test_data/TD-TC-000437.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-000437 | - | [TD-TC-000437.step1.auth-only.json line 54](../run_set_24_11_mastercard/test_data/TD-TC-000437.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=FD5CD1B0D2B9C851, 9F36=1E97, 9F37=1DEE3613, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-000459 | - | [TD-TC-000459.step1.auth-only.json line 51](../run_set_24_11_mastercard/test_data/TD-TC-000459.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-000459 | - | [TD-TC-000459.step1.auth-only.json line 54](../run_set_24_11_mastercard/test_data/TD-TC-000459.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=9C226D62D54D309C, 9F36=C644, 9F37=FB0C1D1F, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-000459 | - | [TD-TC-000459.step1.auth-only.json line 54](../run_set_24_11_mastercard/test_data/TD-TC-000459.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `22 tags, CVM 9F34 = 5E0302` | Contactless chip data reuses the contact tag set |
| TC-000950 | - | [TD-TC-000950.json line 51](../run_set_24_11_mastercard/test_data/TD-TC-000950.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-000950 | - | [TD-TC-000950.json line 54](../run_set_24_11_mastercard/test_data/TD-TC-000950.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=0708EBC206F84728, 9F36=857A, 9F37=79BD9760, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-000438 | - | [TD-TC-000438.step1.auth-only.json line 51](../run_set_24_11_mastercard/test_data/TD-TC-000438.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-000438 | - | [TD-TC-000438.step1.auth-only.json line 54](../run_set_24_11_mastercard/test_data/TD-TC-000438.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=B194A703F3683982, 9F36=99AE, 9F37=41E27C24, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-000973 | - | [TD-TC-000973.json line 51](../run_set_24_11_mastercard/test_data/TD-TC-000973.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-000973 | - | [TD-TC-000973.json line 54](../run_set_24_11_mastercard/test_data/TD-TC-000973.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=1FF743C2CD1132FB, 9F36=E33F, 9F37=30BDE296, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-000633 | - | [TD-TC-000633.step1.return.json line 51](../run_set_24_11_mastercard/test_data/TD-TC-000633.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-000633 | - | [TD-TC-000633.step1.return.json line 54](../run_set_24_11_mastercard/test_data/TD-TC-000633.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=A1412E1A904CD03C, 9F36=4CA5, 9F37=9403166C, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |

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

- Element 187 CA Public Key File Checksum (Chapter 13), PDF p.477 (printed 13-137): "Once received, the checksum must be used for all subsequent EMV transaction requests from this device." ([ATL105 text line 26381](../specifications/ATL105/docs/specs/extracted_text_new.txt#L26381))
- Element 190 EMV Chip Data (Chapter 13), PDF p.478 (printed 13-138): "All data elements must contain the exact values that were present on the card to terminal interface." ([ATL105 text line 26438](../specifications/ATL105/docs/specs/extracted_text_new.txt#L26438))
- Appendix R. EMV Chip Data Example, PDF p.697 (printed Appendix R-1): "The below table does not contain complete list of tags." ([ATL105 text line 37728](../specifications/ATL105/docs/specs/extracted_text_new.txt#L37728))

<a id="d15"></a>

## Defect 15: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 1 shown (103 in the run) · **Defect id:** I-12 (new in this run (0 test cases in 20-11))

<details><summary>All 103 test cases of the run with this defect (click to expand)</summary>

[TC-000040](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L40), [TC-000050](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L50), [TC-000078](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L78), [TC-000104](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L104), [TC-000151](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L151), [TC-000154](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L154), [TC-000196](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L196), [TC-000199](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L199), [TC-000241](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L241), [TC-000244](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L244), [TC-000291](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L291), [TC-000296](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L296), [TC-000342](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L342), [TC-000384](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L384), [TC-000387](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L387), [TC-000405](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L405), [TC-000419](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L419), [TC-000440](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L440), [TC-000441](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L441), [TC-000462](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L462), [TC-000463](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L463), [TC-000485](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L485), [TC-000486](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L486), [TC-000504](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L504), [TC-000505](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L505), [TC-000523](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L523), [TC-000524](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L524), [TC-000542](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L542), [TC-000543](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L543), [TC-000562](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L562), [TC-000563](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L563), [TC-000581](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L581), [TC-000582](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L582), [TC-000595](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L595), [TC-000596](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L596), [TC-000597](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L597), [TC-000598](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L598), [TC-000599](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L599), [TC-000600](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L600), [TC-000601](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L601), [TC-000602](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L602), [TC-000603](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L603), [TC-000604](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L604), [TC-000605](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L605), [TC-000625](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L625), [TC-000626](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L626), [TC-000635](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L635), [TC-000644](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L644), [TC-000652](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L652), [TC-000662](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L662), [TC-000670](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L670), [TC-000678](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L678), [TC-000686](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L686), [TC-000694](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L694), [TC-000698](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L698), [TC-000702](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L702), [TC-000705](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L705), [TC-000708](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L708), [TC-000711](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L711), [TC-000714](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L714), [TC-000717](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L717), [TC-000720](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L720), [TC-000722](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L722), [TC-000724](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L724), [TC-000726](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L726), [TC-000728](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L728), [TC-000731](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L731), [TC-000733](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L733), [TC-000735](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L735), [TC-000737](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L737), [TC-000739](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L739), [TC-000741](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L741), [TC-000743](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L743), [TC-000745](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L745), [TC-000747](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L747), [TC-000749](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L749), [TC-000755](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L755), [TC-000761](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L761), [TC-000766](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L766), [TC-000771](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L771), [TC-000776](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L776), [TC-000781](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L781), [TC-000786](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L786), [TC-000788](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L788), [TC-000790](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L790), [TC-000792](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L792), [TC-000794](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L794), [TC-000796](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L796), [TC-000798](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L798), [TC-000800](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L800), [TC-000817](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L817), [TC-000827](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L827), [TC-000836](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L836), [TC-000845](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L845), [TC-000854](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L854), [TC-000865](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L865), [TC-000876](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L876), [TC-000889](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L889), [TC-000898](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L898), [TC-000907](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L907), [TC-000952](#tc-000952), [TC-000953](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L953), [TC-000970](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L970)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-000952](#tc-000952) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L952)) | `needs_client_input` | SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined | Required field Prompt Code omitted | [TD-TC-000952.json](../run_set_24_11_mastercard/test_data/TD-TC-000952.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-000952 | 1 | [TD-TC-000952.json line 11](../run_set_24_11_mastercard/test_data/TD-TC-000952.json#L11) → `Standard Message Data Segment → AccountNumber` | `5187745894117864` | Declared stand-in (awaiting_client_value): Account Number |

### Expected behavior

- Client to supply the value; recalculate the segment length when it is filled in.

### Why it matters

- Declared stand-in: test_data_meta/TD-TC-000952.meta.json lists AccountNumber = '5187745894117864' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5187745894117864'.

### Acceptance criteria

- Client to supply the value; recalculate the segment length when it is filled in.

**Test data excerpt - [TC-000952](#tc-000952), step 1, `TD-TC-000952.json` (selected fields, actual then expected):**

```jsonc
// actual - line 11
"AccountNumber": "5187745894117864",
// expected
"AccountNumber": "5187745894117864",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d16"></a>

## Defect 16: Expected Response Code not stated for a step, or several codes accepted

**Priority:** Medium · **Kind:** Test case issue to correct · **Test cases:** 4 shown (279 in the run) · **Defect id:** C-04 (also in 20-11 (256 test cases))

<details><summary>All 279 test cases of the run with this defect (click to expand)</summary>

[TC-000028](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L28), [TC-000029](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L29), [TC-000030](#tc-000030), [TC-000032](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L32), [TC-000034](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L34), [TC-000035](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L35), [TC-000036](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L36), [TC-000037](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L37), [TC-000038](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L38), [TC-000082](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L82), [TC-000083](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L83), [TC-000084](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L84), [TC-000086](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L86), [TC-000088](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L88), [TC-000089](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L89), [TC-000090](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L90), [TC-000091](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L91), [TC-000092](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L92), [TC-000108](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L108), [TC-000109](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L109), [TC-000139](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L139), [TC-000140](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L140), [TC-000141](#tc-000141), [TC-000143](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L143), [TC-000145](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L145), [TC-000146](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L146), [TC-000147](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L147), [TC-000148](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L148), [TC-000149](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L149), [TC-000157](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L157), [TC-000184](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L184), [TC-000185](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L185), [TC-000186](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L186), [TC-000188](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L188), [TC-000190](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L190), [TC-000191](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L191), [TC-000192](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L192), [TC-000193](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L193), [TC-000194](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L194), [TC-000229](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L229), [TC-000230](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L230), [TC-000231](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L231), [TC-000233](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L233), [TC-000235](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L235), [TC-000236](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L236), [TC-000237](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L237), [TC-000238](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L238), [TC-000239](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L239), [TC-000279](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L279), [TC-000280](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L280), [TC-000281](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L281), [TC-000283](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L283), [TC-000285](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L285), [TC-000286](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L286), [TC-000287](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L287), [TC-000288](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L288), [TC-000289](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L289), [TC-000300](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L300), [TC-000327](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L327), [TC-000328](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L328), [TC-000329](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L329), [TC-000331](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L331), [TC-000333](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L333), [TC-000334](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L334), [TC-000335](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L335), [TC-000336](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L336), [TC-000337](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L337), [TC-000372](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L372), [TC-000373](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L373), [TC-000374](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L374), [TC-000376](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L376), [TC-000378](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L378), [TC-000379](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L379), [TC-000380](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L380), [TC-000381](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L381), [TC-000382](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L382), [TC-000390](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L390), [TC-000391](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L391), [TC-000398](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L398), [TC-000399](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L399), [TC-000400](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L400), [TC-000401](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L401), [TC-000402](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L402), [TC-000403](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L403), [TC-000412](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L412), [TC-000413](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L413), [TC-000414](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L414), [TC-000415](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L415), [TC-000416](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L416), [TC-000417](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L417), [TC-000426](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L426), [TC-000430](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L430), [TC-000434](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L434), [TC-000435](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L435), [TC-000436](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L436), [TC-000448](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L448), [TC-000452](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L452), [TC-000456](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L456), [TC-000457](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L457), [TC-000458](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L458), [TC-000464](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L464), [TC-000466](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L466), [TC-000474](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L474), [TC-000478](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L478), [TC-000480](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L480), [TC-000481](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L481), [TC-000482](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L482), [TC-000493](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L493), [TC-000497](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L497), [TC-000499](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L499), [TC-000500](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L500), [TC-000501](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L501), [TC-000512](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L512), [TC-000516](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L516), [TC-000518](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L518), [TC-000519](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L519), [TC-000520](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L520), [TC-000531](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L531), [TC-000535](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L535), [TC-000537](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L537), [TC-000538](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L538), [TC-000539](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L539), [TC-000551](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L551), [TC-000555](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L555), [TC-000557](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L557), [TC-000558](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L558), [TC-000559](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L559), [TC-000570](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L570), [TC-000574](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L574), [TC-000576](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L576), [TC-000577](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L577), [TC-000578](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L578), [TC-000588](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L588), [TC-000590](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L590), [TC-000591](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L591), [TC-000592](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L592), [TC-000597](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L597), [TC-000598](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L598), [TC-000599](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L599), [TC-000600](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L600), [TC-000601](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L601), [TC-000602](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L602), [TC-000603](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L603), [TC-000604](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L604), [TC-000605](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L605), [TC-000618](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L618), [TC-000620](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L620), [TC-000621](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L621), [TC-000622](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L622), [TC-000627](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L627), [TC-000628](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L628), [TC-000629](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L629), [TC-000630](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L630), [TC-000631](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L631), [TC-000632](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L632), [TC-000633](#tc-000633), [TC-000634](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L634), [TC-000636](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L636), [TC-000637](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L637), [TC-000638](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L638), [TC-000639](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L639), [TC-000640](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L640), [TC-000641](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L641), [TC-000642](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L642), [TC-000643](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L643), [TC-000645](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L645), [TC-000646](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L646), [TC-000647](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L647), [TC-000648](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L648), [TC-000649](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L649), [TC-000650](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L650), [TC-000651](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L651), [TC-000653](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L653), [TC-000654](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L654), [TC-000655](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L655), [TC-000656](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L656), [TC-000657](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L657), [TC-000658](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L658), [TC-000659](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L659), [TC-000660](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L660), [TC-000661](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L661), [TC-000663](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L663), [TC-000664](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L664), [TC-000665](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L665), [TC-000666](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L666), [TC-000667](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L667), [TC-000668](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L668), [TC-000669](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L669), [TC-000671](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L671), [TC-000672](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L672), [TC-000673](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L673), [TC-000674](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L674), [TC-000675](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L675), [TC-000676](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L676), [TC-000677](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L677), [TC-000679](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L679), [TC-000680](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L680), [TC-000681](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L681), [TC-000682](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L682), [TC-000683](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L683), [TC-000684](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L684), [TC-000685](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L685), [TC-000687](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L687), [TC-000688](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L688), [TC-000689](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L689), [TC-000690](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L690), [TC-000691](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L691), [TC-000692](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L692), [TC-000693](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L693), [TC-000695](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L695), [TC-000696](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L696), [TC-000697](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L697), [TC-000699](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L699), [TC-000700](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L700), [TC-000701](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L701), [TC-000703](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L703), [TC-000704](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L704), [TC-000706](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L706), [TC-000707](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L707), [TC-000709](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L709), [TC-000710](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L710), [TC-000712](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L712), [TC-000713](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L713), [TC-000715](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L715), [TC-000716](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L716), [TC-000718](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L718), [TC-000719](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L719), [TC-000752](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L752), [TC-000758](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L758), [TC-000764](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L764), [TC-000769](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L769), [TC-000774](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L774), [TC-000779](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L779), [TC-000784](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L784), [TC-000801](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L801), [TC-000802](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L802), [TC-000803](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L803), [TC-000804](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L804), [TC-000805](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L805), [TC-000806](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L806), [TC-000807](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L807), [TC-000811](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L811), [TC-000812](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L812), [TC-000821](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L821), [TC-000822](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L822), [TC-000831](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L831), [TC-000832](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L832), [TC-000840](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L840), [TC-000841](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L841), [TC-000849](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L849) and 29 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-000030](#tc-000030) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L30)) | `needs_client_input` | EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | Valid flow: Purchase/Capture partially approved -> Purchase Reversal for the approved amount | [TD-TC-000030.step1.purchase.json](../run_set_24_11_mastercard/test_data/TD-TC-000030.step1.purchase.json), [TD-TC-000030.step2.void.json](../run_set_24_11_mastercard/test_data/TD-TC-000030.step2.void.json) |
| [TC-000141](#tc-000141) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L141)) | `needs_client_input` | Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | Valid flow: Purchase/Capture partially approved -> Purchase Reversal for the approved amount | [TD-TC-000141.step1.purchase.json](../run_set_24_11_mastercard/test_data/TD-TC-000141.step1.purchase.json), [TD-TC-000141.step2.void.json](../run_set_24_11_mastercard/test_data/TD-TC-000141.step2.void.json) |
| [TC-000973](#tc-000973) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L973)) | `needs_client_input` | EMV Contact Chip Balance Inquiry Information Byte exactly at its documented maximum length (1 bytes) is accepted → approved | Information Byte exactly at its documented maximum length (1 bytes) is accepted | [TD-TC-000973.json](../run_set_24_11_mastercard/test_data/TD-TC-000973.json) |
| [TC-000633](#tc-000633) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L633)) | `requires_review` | EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-000633.step1.return.json](../run_set_24_11_mastercard/test_data/TD-TC-000633.step1.return.json), [TD-TC-000633.step2.totals.json](../run_set_24_11_mastercard/test_data/TD-TC-000633.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-000030 | - | test case record [test_cases.jsonl line 30](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L30) → `expected_response.response_code (step 2)` | `expected_response.response_code (step 2)` = `null` | The test case accepts several Response Codes instead of one |
| TC-000141 | - | test case record [test_cases.jsonl line 141](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L141) → `expected_response.response_code (step 2)` | `expected_response.response_code (step 2)` = `null` | The test case accepts several Response Codes instead of one |
| TC-000973 | - | test case record [test_cases.jsonl line 973](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L973) → `step 1 expected_response` | `step 1 expected_response` = `null` | The test case does not state the expected Response Code |
| TC-000633 | - | test case record [test_cases.jsonl line 633](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L633) → `step 1 expected_response` | `step 1 expected_response` = `null` | The test case does not state the expected Response Code |

### Expected behavior

- State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
- State the expected Response Code for this transaction type (from BUYPASS or a reference run).

### Why it matters

- The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the void step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.
- The expected response is left open ('?'), so a run cannot pass or fail on the Response Code. Element 83 has a separate approval code for each kind of transaction.

### Acceptance criteria

- State the expected Response Code (from BUYPASS or a reference run).

**Specification reference (ATL105, word for word):**

- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "0 Approved—Purchase/Capture" ([ATL105 text line 23207](../specifications/ATL105/docs/specs/extracted_text_new.txt#L23207))
- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "2 Approved—Authorization only" ([ATL105 text line 23210](../specifications/ATL105/docs/specs/extracted_text_new.txt#L23210))

<a id="d17"></a>

## Defect 17: Other points to confirm

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 4 shown (70 in the run) · **Defect id:** S-05 (also in 20-11 (15 test cases))

<details><summary>All 70 test cases of the run with this defect (click to expand)</summary>

[TC-000030](#tc-000030), [TC-000031](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L31), [TC-000084](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L84), [TC-000085](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L85), [TC-000141](#tc-000141), [TC-000142](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L142), [TC-000186](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L186), [TC-000187](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L187), [TC-000231](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L231), [TC-000232](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L232), [TC-000281](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L281), [TC-000282](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L282), [TC-000329](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L329), [TC-000330](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L330), [TC-000374](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L374), [TC-000375](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L375), [TC-000424](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L424), [TC-000425](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L425), [TC-000427](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L427), [TC-000428](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L428), [TC-000429](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L429), [TC-000430](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L430), [TC-000431](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L431), [TC-000432](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L432), [TC-000433](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L433), [TC-000437](#tc-000437), [TC-000440](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L440), [TC-000446](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L446), [TC-000447](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L447), [TC-000449](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L449), [TC-000450](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L450), [TC-000451](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L451), [TC-000452](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L452), [TC-000453](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L453), [TC-000454](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L454), [TC-000455](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L455), [TC-000459](#tc-000459), [TC-000462](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L462), [TC-000478](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L478), [TC-000479](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L479), [TC-000497](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L497), [TC-000498](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L498), [TC-000516](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L516), [TC-000517](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L517), [TC-000535](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L535), [TC-000536](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L536), [TC-000555](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L555), [TC-000556](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L556), [TC-000574](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L574), [TC-000575](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L575), [TC-000857](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L857), [TC-000858](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L858), [TC-000859](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L859), [TC-000860](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L860), [TC-000861](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L861), [TC-000862](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L862), [TC-000863](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L863), [TC-000868](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L868), [TC-000869](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L869), [TC-000870](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L870), [TC-000871](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L871), [TC-000872](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L872), [TC-000873](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L873), [TC-000874](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L874), [TC-000886](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L886), [TC-000887](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L887), [TC-000895](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L895), [TC-000896](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L896), [TC-000904](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L904), [TC-000905](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L905)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-000030](#tc-000030) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L30)) | `needs_client_input` | EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | Valid flow: Purchase/Capture partially approved -> Purchase Reversal for the approved amount | [TD-TC-000030.step1.purchase.json](../run_set_24_11_mastercard/test_data/TD-TC-000030.step1.purchase.json), [TD-TC-000030.step2.void.json](../run_set_24_11_mastercard/test_data/TD-TC-000030.step2.void.json) |
| [TC-000437](#tc-000437) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L437)) | `requires_review` | EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-000437.step1.auth-only.json](../run_set_24_11_mastercard/test_data/TD-TC-000437.step1.auth-only.json), [TD-TC-000437.step2.completion.json](../run_set_24_11_mastercard/test_data/TD-TC-000437.step2.completion.json), [TD-TC-000437.step3.totals.json](../run_set_24_11_mastercard/test_data/TD-TC-000437.step3.totals.json) |
| [TC-000459](#tc-000459) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L459)) | `requires_review` | EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-000459.step1.auth-only.json](../run_set_24_11_mastercard/test_data/TD-TC-000459.step1.auth-only.json), [TD-TC-000459.step2.completion.json](../run_set_24_11_mastercard/test_data/TD-TC-000459.step2.completion.json), [TD-TC-000459.step3.totals.json](../run_set_24_11_mastercard/test_data/TD-TC-000459.step3.totals.json) |
| [TC-000141](#tc-000141) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L141)) | `needs_client_input` | Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | Valid flow: Purchase/Capture partially approved -> Purchase Reversal for the approved amount | [TD-TC-000141.step1.purchase.json](../run_set_24_11_mastercard/test_data/TD-TC-000141.step1.purchase.json), [TD-TC-000141.step2.void.json](../run_set_24_11_mastercard/test_data/TD-TC-000141.step2.void.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-000030 | 1 | test case record [test_cases.jsonl line 30](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L30) → `step 1 expected Response Code` | `step 1 expected Response Code` = `null` | Step 1 needs a partial-approval test card |
| TC-000437 | 2 | TD-TC-000437.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |
| TC-000459 | 2 | TD-TC-000459.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |
| TC-000141 | 1 | test case record [test_cases.jsonl line 141](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L141) → `step 1 expected Response Code` | `step 1 expected Response Code` = `null` | Step 1 needs a partial-approval test card |

### Expected behavior

- Client to supply a partial-approval test card or simulator trigger (the test case is already 'needs_client_input').
- Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130.

### Why it matters

- Step 1 expects Response Code F (partial approval). BUYPASS returns F only when Partial Approval Indicator 1 is sent and the network approves less than the $15.00 requested, so the test needs a card whose available balance is below $15.00.
- ATL105 says EMV data is not required on reversal transactions, but it says nothing about completions. The completion is a preauthorized Purchase/Capture (it carries the authorization's Approval Number).

### Acceptance criteria

- Confirm with BUYPASS / SME.

**Specification reference (ATL105, word for word):**

- Section 10.1.2.1 Partial Approval Transaction, PDF p.84 (printed 10-5): "This information is returned when a Partial Approval Indicator value of 1 is sent in Partial Approval Indicator (Element No. 121)." ([ATL105 text line 4134](../specifications/ATL105/docs/specs/extracted_text_new.txt#L4134))
- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "F Approved—Partial approval" ([ATL105 text line 23231](../specifications/ATL105/docs/specs/extracted_text_new.txt#L23231))
- Element 121 Partial Approval Indicator (Chapter 13), PDF p.440 (printed 13-100): "the network can approve an amount that is less than the amount in the Authorization request" ([ATL105 text line 24866](../specifications/ATL105/docs/specs/extracted_text_new.txt#L24866))
- Section 10.14.2.4 Supported Transaction Types (EMV), PDF p.161 (printed 10-82): "EMV data is not required on Reversal transactions." ([ATL105 text line 7663](../specifications/ATL105/docs/specs/extracted_text_new.txt#L7663))
- Element 5 Approval Number (Chapter 13), PDF p.368 (printed 13-28): "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ([ATL105 text line 21570](../specifications/ATL105/docs/specs/extracted_text_new.txt#L21570))

<a id="d18"></a>

## Defect 18: Totals Request device versions are generated placeholders

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 4 shown (74 in the run) · **Defect id:** I-05 (also in 20-11 (84 test cases))

<details><summary>All 74 test cases of the run with this defect (click to expand)</summary>

[TC-000038](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L38), [TC-000039](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L39), [TC-000092](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L92), [TC-000093](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L93), [TC-000149](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L149), [TC-000150](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L150), [TC-000194](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L194), [TC-000195](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L195), [TC-000239](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L239), [TC-000240](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L240), [TC-000289](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L289), [TC-000290](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L290), [TC-000337](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L337), [TC-000338](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L338), [TC-000382](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L382), [TC-000383](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L383), [TC-000403](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L403), [TC-000404](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L404), [TC-000417](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L417), [TC-000418](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L418), [TC-000436](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L436), [TC-000437](#tc-000437), [TC-000438](#tc-000438), [TC-000458](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L458), [TC-000459](#tc-000459), [TC-000460](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L460), [TC-000482](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L482), [TC-000483](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L483), [TC-000484](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L484), [TC-000501](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L501), [TC-000502](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L502), [TC-000503](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L503), [TC-000520](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L520), [TC-000521](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L521), [TC-000522](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L522), [TC-000539](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L539), [TC-000540](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L540), [TC-000541](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L541), [TC-000559](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L559), [TC-000560](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L560), [TC-000561](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L561), [TC-000578](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L578), [TC-000579](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L579), [TC-000580](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L580), [TC-000592](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L592), [TC-000593](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L593), [TC-000594](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L594), [TC-000622](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L622), [TC-000623](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L623), [TC-000624](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L624), [TC-000632](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L632), [TC-000633](#tc-000633), [TC-000641](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L641), [TC-000642](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L642), [TC-000650](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L650), [TC-000651](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L651), [TC-000660](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L660), [TC-000661](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L661), [TC-000668](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L668), [TC-000669](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L669), [TC-000676](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L676), [TC-000677](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L677), [TC-000684](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L684), [TC-000685](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L685), [TC-000692](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L692), [TC-000693](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L693), [TC-000696](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L696), [TC-000700](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L700), [TC-000704](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L704), [TC-000707](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L707), [TC-000710](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L710), [TC-000713](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L713), [TC-000716](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L716), [TC-000719](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L719)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-000437](#tc-000437) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L437)) | `requires_review` | EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-000437.step1.auth-only.json](../run_set_24_11_mastercard/test_data/TD-TC-000437.step1.auth-only.json), [TD-TC-000437.step2.completion.json](../run_set_24_11_mastercard/test_data/TD-TC-000437.step2.completion.json), [TD-TC-000437.step3.totals.json](../run_set_24_11_mastercard/test_data/TD-TC-000437.step3.totals.json) |
| [TC-000459](#tc-000459) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L459)) | `requires_review` | EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-000459.step1.auth-only.json](../run_set_24_11_mastercard/test_data/TD-TC-000459.step1.auth-only.json), [TD-TC-000459.step2.completion.json](../run_set_24_11_mastercard/test_data/TD-TC-000459.step2.completion.json), [TD-TC-000459.step3.totals.json](../run_set_24_11_mastercard/test_data/TD-TC-000459.step3.totals.json) |
| [TC-000438](#tc-000438) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L438)) | `requires_review` | EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-000438.step1.auth-only.json](../run_set_24_11_mastercard/test_data/TD-TC-000438.step1.auth-only.json), [TD-TC-000438.step2.totals.json](../run_set_24_11_mastercard/test_data/TD-TC-000438.step2.totals.json) |
| [TC-000633](#tc-000633) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L633)) | `requires_review` | EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-000633.step1.return.json](../run_set_24_11_mastercard/test_data/TD-TC-000633.step1.return.json), [TD-TC-000633.step2.totals.json](../run_set_24_11_mastercard/test_data/TD-TC-000633.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-000437 | 3 | [TD-TC-000437.step3.totals.json line 5](../run_set_24_11_mastercard/test_data/TD-TC-000437.step3.totals.json#L5) → `Totals Data Segment` | `MZ3AAYCX, QQND0U7W, TTHXJWLT` | The device version fields of the Totals Request are generated values |
| TC-000459 | 3 | [TD-TC-000459.step3.totals.json line 5](../run_set_24_11_mastercard/test_data/TD-TC-000459.step3.totals.json#L5) → `Totals Data Segment` | `X48LR0B3, QGVEXCAB, PHPIJIKC` | The device version fields of the Totals Request are generated values |
| TC-000438 | 2 | [TD-TC-000438.step2.totals.json line 5](../run_set_24_11_mastercard/test_data/TD-TC-000438.step2.totals.json#L5) → `Totals Data Segment` | `V4D52HRH, 4PYV238Z, SETJSZHM` | The device version fields of the Totals Request are generated values |
| TC-000633 | 2 | [TD-TC-000633.step2.totals.json line 5](../run_set_24_11_mastercard/test_data/TD-TC-000633.step2.totals.json#L5) → `Totals Data Segment` | `EC1AYF6Q, ICIUZVQS, 73FB5C66` | The device version fields of the Totals Request are generated values |

### Expected behavior

- Use the versions of the certified device that runs the test.

### Why it matters

- ATL105 requires the device's hardware, software and firmware versions on a Totals Request. The test case generated random values, so they do not identify a certified device.

### Acceptance criteria

- Client to supply the versions of the certified device.

**Specification reference (ATL105, word for word):**

- Element 43 Hardware Version (Chapter 13), PDF p.386 (printed 13-46): "Fixed length of four or eight alphanumeric characters" ([ATL105 text line 22384](../specifications/ATL105/docs/specs/extracted_text_new.txt#L22384))
- Element 96 Software Version (Chapter 13), PDF p.414 (printed 13-74): "Fixed length of eight alphanumeric characters" ([ATL105 text line 23657](../specifications/ATL105/docs/specs/extracted_text_new.txt#L23657))
- Element 39 Firmware Version (Chapter 13), PDF p.384 (printed 13-44): "Fixed length of eight alphanumeric characters" ([ATL105 text line 22307](../specifications/ATL105/docs/specs/extracted_text_new.txt#L22307))

**Test data excerpt - [TC-000437](#tc-000437), step 3, `TD-TC-000437.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d19"></a>

## Defect 19: Totals: Authorization Only (AO) bucket after the flow

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 2 shown (10 in the run) · **Defect id:** S-02 (also in 20-11 (20 test cases))

<details><summary>All 10 test cases of the run with this defect (click to expand)</summary>

[TC-000437](#tc-000437), [TC-000459](#tc-000459), [TC-000483](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L483), [TC-000502](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L502), [TC-000521](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L521), [TC-000540](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L540), [TC-000560](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L560), [TC-000579](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L579), [TC-000593](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L593), [TC-000623](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L623)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-000437](#tc-000437) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L437)) | `requires_review` | EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-000437.step1.auth-only.json](../run_set_24_11_mastercard/test_data/TD-TC-000437.step1.auth-only.json), [TD-TC-000437.step2.completion.json](../run_set_24_11_mastercard/test_data/TD-TC-000437.step2.completion.json), [TD-TC-000437.step3.totals.json](../run_set_24_11_mastercard/test_data/TD-TC-000437.step3.totals.json) |
| [TC-000459](#tc-000459) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L459)) | `requires_review` | EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-000459.step1.auth-only.json](../run_set_24_11_mastercard/test_data/TD-TC-000459.step1.auth-only.json), [TD-TC-000459.step2.completion.json](../run_set_24_11_mastercard/test_data/TD-TC-000459.step2.completion.json), [TD-TC-000459.step3.totals.json](../run_set_24_11_mastercard/test_data/TD-TC-000459.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-000437 | 3 | [TD-TC-000437.step3.totals.json line 5](../run_set_24_11_mastercard/test_data/TD-TC-000437.step3.totals.json#L5) → `Totals Data Segment` | `CC  ` | The Authorization Only step has no AO bucket in the totals |
| TC-000459 | 3 | [TD-TC-000459.step3.totals.json line 5](../run_set_24_11_mastercard/test_data/TD-TC-000459.step3.totals.json#L5) → `Totals Data Segment` | `CC  ` | The Authorization Only step has no AO bucket in the totals |

### Expected behavior

- Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.

### Why it matters

- Section 12.6 lists Preauthorization (AO) as bucket 4, and the grand total leaves the AO bucket out. This flow has an approved Authorization Only, but only the CC bucket is sent. ATL105 says cancellations subtract from the AO bucket; it does not say whether a completed authorization stays in it.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" ([ATL105 text line 3719](../specifications/ATL105/docs/specs/extracted_text_new.txt#L3719))

**Test data excerpt - [TC-000437](#tc-000437), step 3, `TD-TC-000437.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d20"></a>

## Defect 20: Expiry format for stored credentials (entry mode 10) not stated

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (107 in the run) · **Defect id:** S-01 (also in 20-11 (172 test cases))

<details><summary>All 107 test cases of the run with this defect (click to expand)</summary>

[TC-000300](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L300), [TC-000301](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L301), [TC-000302](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L302), [TC-000303](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L303), [TC-000304](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L304), [TC-000305](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L305), [TC-000306](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L306), [TC-000307](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L307), [TC-000308](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L308), [TC-000309](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L309), [TC-000310](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L310), [TC-000311](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L311), [TC-000312](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L312), [TC-000313](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L313), [TC-000314](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L314), [TC-000315](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L315), [TC-000316](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L316), [TC-000317](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L317), [TC-000318](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L318), [TC-000319](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L319), [TC-000320](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L320), [TC-000321](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L321), [TC-000322](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L322), [TC-000323](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L323), [TC-000324](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L324), [TC-000325](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L325), [TC-000326](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L326), [TC-000327](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L327), [TC-000328](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L328), [TC-000329](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L329), [TC-000330](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L330), [TC-000331](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L331), [TC-000332](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L332), [TC-000333](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L333), [TC-000334](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L334), [TC-000335](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L335), [TC-000336](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L336), [TC-000337](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L337), [TC-000338](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L338), [TC-000339](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L339), [TC-000340](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L340), [TC-000341](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L341), [TC-000342](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L342), [TC-000343](#tc-000343), [TC-000344](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L344), [TC-000345](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L345), [TC-000346](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L346), [TC-000406](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L406), [TC-000407](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L407), [TC-000408](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L408), [TC-000409](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L409), [TC-000410](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L410), [TC-000411](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L411), [TC-000412](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L412), [TC-000413](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L413), [TC-000414](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L414), [TC-000415](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L415), [TC-000416](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L416), [TC-000417](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L417), [TC-000418](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L418), [TC-000419](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L419), [TC-000544](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L544), [TC-000545](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L545), [TC-000546](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L546), [TC-000547](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L547), [TC-000548](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L548), [TC-000549](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L549), [TC-000550](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L550), [TC-000551](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L551), [TC-000552](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L552), [TC-000553](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L553), [TC-000554](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L554), [TC-000555](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L555), [TC-000556](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L556), [TC-000557](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L557), [TC-000558](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L558), [TC-000559](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L559), [TC-000560](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L560), [TC-000561](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L561), [TC-000562](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L562), [TC-000563](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L563), [TC-000612](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L612), [TC-000613](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L613), [TC-000614](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L614), [TC-000615](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L615), [TC-000616](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L616), [TC-000617](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L617), [TC-000618](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L618), [TC-000619](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L619), [TC-000620](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L620), [TC-000621](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L621), [TC-000622](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L622), [TC-000623](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L623), [TC-000624](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L624), [TC-000625](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L625), [TC-000626](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L626), [TC-000679](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L679), [TC-000680](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L680), [TC-000681](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L681), [TC-000682](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L682), [TC-000683](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L683), [TC-000684](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L684), [TC-000685](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L685), [TC-000686](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L686), [TC-000715](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L715), [TC-000716](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L716), [TC-000717](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L717)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-000343](#tc-000343) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L343)) | `needs_client_input` | Credential on File Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved | Response / oracle check: Purchase/Capture sending Merchant Supplementary Data -> Merchant Advice Code returned | [TD-TC-000343.json](../run_set_24_11_mastercard/test_data/TD-TC-000343.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-000343 | - | Card Discretionary Block Data (entry mode 10 steps) | `0929` | Expiry format for stored credentials is not stated |

### Expected behavior

- Confirm the expiry format for entry mode 10 with BUYPASS.

### Why it matters

- The stored-credential steps send the expiry as MMYY, the format for manually entered cards. ATL105 also says that card data the merchant stored is sent as Account Number = YYMM. Entry mode 10 uses stored credentials, and the spec does not say which of the two applies.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.372 (printed 13-32): "For a card whose number has been manually entered, the expiration date is in MMYY format" ([ATL105 text line 21761](../specifications/ATL105/docs/specs/extracted_text_new.txt#L21761))
- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." ([ATL105 text line 4564](../specifications/ATL105/docs/specs/extracted_text_new.txt#L4564))

<a id="d21"></a>

## Defect 21: Same request as another test case (difference only on the device / response side)

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (94 in the run) · **Defect id:** C-08 (also in 20-11 (124 test cases))

<details><summary>All 94 test cases of the run with this defect (click to expand)</summary>

[TC-000111](#tc-000111), [TC-000115](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L115), [TC-000120](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L120), [TC-000121](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L121), [TC-000122](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L122), [TC-000123](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L123), [TC-000124](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L124), [TC-000125](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L125), [TC-000126](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L126), [TC-000127](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L127), [TC-000128](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L128), [TC-000129](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L129), [TC-000134](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L134), [TC-000136](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L136), [TC-000137](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L137), [TC-000159](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L159), [TC-000163](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L163), [TC-000168](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L168), [TC-000169](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L169), [TC-000170](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L170), [TC-000171](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L171), [TC-000172](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L172), [TC-000173](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L173), [TC-000174](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L174), [TC-000179](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L179), [TC-000181](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L181), [TC-000182](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L182), [TC-000203](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L203), [TC-000207](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L207), [TC-000212](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L212), [TC-000213](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L213), [TC-000214](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L214), [TC-000215](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L215), [TC-000216](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L216), [TC-000217](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L217), [TC-000218](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L218), [TC-000223](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L223), [TC-000225](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L225), [TC-000226](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L226), [TC-000227](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L227), [TC-000228](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L228), [TC-000249](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L249), [TC-000253](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L253), [TC-000258](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L258), [TC-000259](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L259), [TC-000260](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L260), [TC-000261](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L261), [TC-000262](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L262), [TC-000263](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L263), [TC-000264](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L264), [TC-000265](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L265), [TC-000266](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L266), [TC-000267](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L267), [TC-000268](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L268), [TC-000269](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L269), [TC-000270](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L270), [TC-000275](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L275), [TC-000277](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L277), [TC-000278](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L278), [TC-000302](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L302), [TC-000303](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L303), [TC-000307](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L307), [TC-000312](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L312), [TC-000313](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L313), [TC-000314](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L314), [TC-000315](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L315), [TC-000316](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L316), [TC-000317](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L317), [TC-000318](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L318), [TC-000324](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L324), [TC-000348](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L348), [TC-000352](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L352), [TC-000357](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L357), [TC-000358](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L358), [TC-000359](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L359), [TC-000360](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L360), [TC-000361](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L361), [TC-000362](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L362), [TC-000363](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L363), [TC-000368](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L368), [TC-000370](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L370), [TC-000371](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L371), [TC-000397](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L397), [TC-000407](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L407), [TC-000545](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L545), [TC-000613](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L613), [TC-000763](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L763), [TC-000768](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L768), [TC-000773](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L773), [TC-000778](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L778), [TC-000783](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L783), [TC-000829](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L829), [TC-000838](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L838), [TC-000847](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L847)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-000111](#tc-000111) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L111)) | `needs_client_input` | Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved | Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information | [TD-TC-000111.json](../run_set_24_11_mastercard/test_data/TD-TC-000111.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-000111 | 1 | TD-TC-000111.json vs TD-TC-000110.json | `expected 0 vs 0` | Same request as TC-000110 (BR1_TS3_TC4) |

### Expected behavior

- Check the difference on the device / in the response; optionally use another card.

### Why it matters

- Apart from the Sequence Number the message is identical to TC-000110 (all segments compared). TC-000110 expects 0; this test expects 0. What makes the two tests different is not in the message sent to BUYPASS.

### Acceptance criteria

- Check the difference on the device or in the response; optionally use another card.

<a id="d22"></a>

## Defect 22: Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (8 in the run) · **Defect id:** S-06 (also in 20-11 (8 test cases))

<details><summary>All 8 test cases of the run with this defect (click to expand)</summary>

[TC-000633](#tc-000633), [TC-000642](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L642), [TC-000651](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L651), [TC-000661](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L661), [TC-000669](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L669), [TC-000677](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L677), [TC-000685](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L685), [TC-000693](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L693)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-000633](#tc-000633) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L633)) | `requires_review` | EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-000633.step1.return.json](../run_set_24_11_mastercard/test_data/TD-TC-000633.step1.return.json), [TD-TC-000633.step2.totals.json](../run_set_24_11_mastercard/test_data/TD-TC-000633.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-000633 | 2 | [TD-TC-000633.step2.totals.json line 5](../run_set_24_11_mastercard/test_data/TD-TC-000633.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

### Why it matters

- Section 9.2: a Merchandise Return increases the count and decreases the dollar amount, so the card bucket nets to count 00001 and amount -$15.00. Card Type Total Amount (Element 15) is a fixed-length unsigned 8-digit amount and ATL105 does not say how a negative net amount is sent; the file sends 00000000.

### Acceptance criteria

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places" ([ATL105 text line 21868](../specifications/ATL105/docs/specs/extracted_text_new.txt#L21868))

**Test data excerpt - [TC-000633](#tc-000633), step 2, `TD-TC-000633.step2.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; S-06: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
```

<a id="d23"></a>

## Defect 23: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Priority:** Low · **Kind:** Citation issue · **Test cases:** 7 shown (127 in the run) · **Defect id:** Q-01, Q-03, Q-04 (also in 20-11 (831 test cases))

<details><summary>All 127 test cases of the run with this defect (click to expand)</summary>

[TC-000002](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L2), [TC-000008](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L8), [TC-000009](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L9), [TC-000018](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L18), [TC-000025](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L25), [TC-000030](#tc-000030), [TC-000031](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L31), [TC-000035](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L35), [TC-000055](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L55), [TC-000061](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L61), [TC-000062](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L62), [TC-000071](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L71), [TC-000079](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L79), [TC-000084](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L84), [TC-000085](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L85), [TC-000089](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L89), [TC-000111](#tc-000111), [TC-000117](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L117), [TC-000128](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L128), [TC-000135](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L135), [TC-000141](#tc-000141), [TC-000142](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L142), [TC-000146](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L146), [TC-000159](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L159), [TC-000165](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L165), [TC-000173](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L173), [TC-000180](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L180), [TC-000186](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L186), [TC-000187](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L187), [TC-000191](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L191), [TC-000203](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L203), [TC-000209](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L209), [TC-000217](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L217), [TC-000224](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L224), [TC-000225](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L225), [TC-000231](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L231), [TC-000232](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L232), [TC-000236](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L236), [TC-000249](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L249), [TC-000255](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L255), [TC-000268](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L268), [TC-000276](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L276), [TC-000281](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L281), [TC-000282](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L282), [TC-000286](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L286), [TC-000300](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L300), [TC-000303](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L303), [TC-000309](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L309), [TC-000317](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L317), [TC-000329](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L329), [TC-000330](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L330), [TC-000334](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L334), [TC-000348](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L348), [TC-000354](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L354), [TC-000362](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L362), [TC-000369](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L369), [TC-000374](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L374), [TC-000375](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L375), [TC-000379](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L379), [TC-000396](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L396), [TC-000430](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L430), [TC-000431](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L431), [TC-000452](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L452), [TC-000453](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L453), [TC-000478](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L478), [TC-000479](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L479), [TC-000497](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L497), [TC-000498](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L498), [TC-000516](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L516), [TC-000517](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L517), [TC-000535](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L535), [TC-000536](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L536), [TC-000555](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L555), [TC-000556](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L556), [TC-000574](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L574), [TC-000575](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L575), [TC-000597](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L597), [TC-000598](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L598), [TC-000599](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L599), [TC-000600](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L600), [TC-000601](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L601), [TC-000602](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L602), [TC-000603](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L603), [TC-000604](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L604), [TC-000605](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L605), [TC-000730](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L730), [TC-000810](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L810), [TC-000820](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L820), [TC-000830](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L830), [TC-000839](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L839), [TC-000848](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L848), [TC-000860](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L860), [TC-000861](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L861), [TC-000871](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L871), [TC-000872](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L872), [TC-000886](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L886), [TC-000887](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L887), [TC-000895](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L895), [TC-000896](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L896), [TC-000904](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L904), [TC-000905](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L905), [TC-000909](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L909), [TC-000915](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L915), [TC-000946](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L946), [TC-000947](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L947), [TC-000949](#tc-000949), [TC-000951](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L951), [TC-000952](#tc-000952), [TC-000953](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L953), [TC-000954](#tc-000954), [TC-000955](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L955), [TC-000956](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L956), [TC-000957](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L957), [TC-000958](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L958), [TC-000959](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L959), [TC-000960](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L960), [TC-000961](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L961), [TC-000962](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L962), [TC-000964](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L964), [TC-000965](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L965), [TC-000966](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L966), [TC-000967](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L967), [TC-000968](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L968), [TC-000969](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L969), [TC-000970](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L970), [TC-000971](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L971), [TC-000973](#tc-000973)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-000949](#tc-000949) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L949)) | `needs_client_input` | EMV Contact Chip Authorization Only Required field EMV Chip Data Length sent empty → declined | Required field EMV Chip Data Length sent empty | [TD-TC-000949.json](../run_set_24_11_mastercard/test_data/TD-TC-000949.json) |
| [TC-000952](#tc-000952) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L952)) | `needs_client_input` | SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined | Required field Prompt Code omitted | [TD-TC-000952.json](../run_set_24_11_mastercard/test_data/TD-TC-000952.json) |
| [TC-000954](#tc-000954) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L954)) | `needs_client_input` | SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Product Code contains a character outside its character type (N) → declined | Product Code contains a character outside its character type (N) | [TD-TC-000954.json](../run_set_24_11_mastercard/test_data/TD-TC-000954.json) |
| [TC-000030](#tc-000030) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L30)) | `needs_client_input` | EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | Valid flow: Purchase/Capture partially approved -> Purchase Reversal for the approved amount | [TD-TC-000030.step1.purchase.json](../run_set_24_11_mastercard/test_data/TD-TC-000030.step1.purchase.json), [TD-TC-000030.step2.void.json](../run_set_24_11_mastercard/test_data/TD-TC-000030.step2.void.json) |
| [TC-000141](#tc-000141) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L141)) | `needs_client_input` | Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | Valid flow: Purchase/Capture partially approved -> Purchase Reversal for the approved amount | [TD-TC-000141.step1.purchase.json](../run_set_24_11_mastercard/test_data/TD-TC-000141.step1.purchase.json), [TD-TC-000141.step2.void.json](../run_set_24_11_mastercard/test_data/TD-TC-000141.step2.void.json) |
| [TC-000973](#tc-000973) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L973)) | `needs_client_input` | EMV Contact Chip Balance Inquiry Information Byte exactly at its documented maximum length (1 bytes) is accepted → approved | Information Byte exactly at its documented maximum length (1 bytes) is accepted | [TD-TC-000973.json](../run_set_24_11_mastercard/test_data/TD-TC-000973.json) |
| [TC-000111](#tc-000111) ([definition](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L111)) | `needs_client_input` | Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved | Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information | [TD-TC-000111.json](../run_set_24_11_mastercard/test_data/TD-TC-000111.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-000949 | - | test case record [test_cases.jsonl line 949](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L949) → `spec_basis[2]` | `spec_basis[2]` = `p.None: "EMV Chip Data Length: N max 3"` | The citation of the rule gives no ATL105 page |
| TC-000952 | - | test case record [test_cases.jsonl line 952](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L952) → `spec_basis[2]` | `spec_basis[2]` = `p.None: "Prompt Code: AN max 4"` | The citation of the rule gives no ATL105 page |
| TC-000954 | - | test case record [test_cases.jsonl line 954](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L954) → `spec_basis[2]` | `spec_basis[2]` = `p.None: "Product Code: N max 3"` | The citation of the rule gives no ATL105 page |
| TC-000030 | - | test case record [test_cases.jsonl line 30](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L30) → `spec_basis[1]` | `spec_basis[1]` = p.87: "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." | The quote cited for p.87 comes from an unrelated section |
| TC-000141 | - | test case record [test_cases.jsonl line 141](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L141) → `spec_basis[1]` | `spec_basis[1]` = p.87: "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." | The quote cited for p.87 comes from an unrelated section |
| TC-000973 | - | test case record [test_cases.jsonl line 973](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L973) → `spec_basis[2]` | `spec_basis[2]` = `p.None: "Information Byte: AN max 1"` | The citation of the rule gives no ATL105 page |
| TC-000111 | - | test case record [test_cases.jsonl line 111](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L111) → `spec_basis[1]` | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` | The quote cited for p.153 is not word-for-word in ATL105 |

### Expected behavior

- Cite the Chapter 13 page of the element and quote its ATL105 text word for word.
- Cite Section 10.1.2.1 Partial Approval Transaction, PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card.
- Quote the text exactly as it appears on the page.

### Why it matters

- The spec_basis entry quotes "EMV Chip Data Length: N max 3" with page = null, so it cannot be traced to ATL105. The text is a summary of the element's attributes, not an ATL105 sentence.
- The quote is word-for-word, but it comes from Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service), PDF p.87 (printed 10-8); that section is about FSA/HRA healthcare benefit cards.
- The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.

**BA explanation:** "Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule."

### Acceptance criteria

- Every spec_basis quote is ATL105 text, word for word, on the cited page and about this transaction.

**Specification reference (ATL105, word for word):**

- Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service), PDF p.87 (printed 10-8): "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." ([ATL105 text line 4272](../specifications/ATL105/docs/specs/extracted_text_new.txt#L4272))
- Section 10.1.2.1 Partial Approval Transaction, PDF p.84 (printed 10-5): "Approved Amount (Element No. 6) contains the approved partial amount, and the POS device must prompt for payment of the remaining balance due on the sale." ([ATL105 text line 4138](../specifications/ATL105/docs/specs/extracted_text_new.txt#L4138))

<a id="not-defects"></a>

## Not defects (shown so they are not raised again)

One row per kind of finding with its first example; each test case section below lists its own.

| Kind | Finding (first example) | Test cases | Actual | Where | Why it is correct |
|---|---|---|---|---|---|
| Information | Join Account Number and expiry with '=' in the wire message | [TC-000219](#tc-000219), [TC-000271](#tc-000271), [TC-000437](#tc-000437), [TC-000459](#tc-000459), [TC-000586](#tc-000586) | `5187270512804249 / 0928` | [TD-TC-000219.step2.reversal.json line 14](../run_set_24_11_mastercard/test_data/TD-TC-000219.step2.reversal.json#L14), [TD-TC-000219.step2.reversal.json line 15](../run_set_24_11_mastercard/test_data/TD-TC-000219.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5187270512804249=0928. No change in the test data. |
| Intended violation of a negative test (correct) | Step 2: same sequence number as the original - check failed | [TC-000219](#tc-000219), [TC-000271](#tc-000271), [TC-000586](#tc-000586) | `000002` | [TD-TC-000219.step2.reversal.json line 22](../run_set_24_11_mastercard/test_data/TD-TC-000219.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `002191`). |
| Intended violation of a negative test (correct) | Segment 100 is missing | [TC-000948](#tc-000948) | `(absent)` | TD-TC-000948.json | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Add Segment 100.`). |
| Intended violation of a negative test (correct) | EMV Chip Data Length (Element 189) does not match the chip data | [TC-000949](#tc-000949) | `` | [TD-TC-000949.json line 53](../run_set_24_11_mastercard/test_data/TD-TC-000949.json#L53) → `EMV Request Data Segment → EMVChipDataLength` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `147`). |
| Intended violation of a negative test (correct) | Prompt Code is empty | [TC-000952](#tc-000952) | `(empty)` | [TD-TC-000952.json line 10](../run_set_24_11_mastercard/test_data/TD-TC-000952.json#L10) → `Standard Message Data Segment → PromptCode` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Prompt Code.`). |
| Intended violation of a negative test (correct) | Product Code Data Segment: Product Code breaks its Chapter 13 format | [TC-000954](#tc-000954) | `00#` | [TD-TC-000954.json line 32](../run_set_24_11_mastercard/test_data/TD-TC-000954.json#L32) → `Product Code Data Segment → ProductCode` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value of type N with exactly 3 characters.`). |
| AI validator rule not applicable - value checked and correct | Card Discretionary Block Data is not valid | [TC-000586](#tc-000586) | `0630` | [TD-TC-000586.step2.completion.json line 15](../run_set_24_11_mastercard/test_data/TD-TC-000586.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | This step completes the Authorization Only of step 1 (preauthorized Purchase/Capture). Credit completions send Account Number = YYMM (Section 10.1.8.2), which is what the file has; the AI rule treated the step as a new purchase. |

<a id="test-data"></a>

## Test data - actual and expected, per test case

For each test case: its findings (actual value, where it is, what it should be), the test data as delivered (click to expand) and the expected test data - the same file with every change; each changed line ends with a `//` comment naming the defect id. Values in `<...>` must come from the client, BUYPASS or the previous response.

<a id="tc-000219"></a>

### TC-000219 (BR1_TS5_TC18) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8020` (Purchase reversal), expected Response Code `1`.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 219](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L219) · **Every field against ATL105:** [Result_MD_Folder/TC-000219.md](Result_MD_Folder/TC-000219.md) · **Step-by-step guide:** [TC-000219-Manual-Validation.md](Manual%20Validation/TC-000219-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0928` | [TD-TC-000219.step2.reversal.json line 15](../run_set_24_11_mastercard/test_data/TD-TC-000219.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `2809` - the expiry as YYMM (the original's MMYY `0928` with month and year swapped), as every follow-on transaction sends it. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-000219.step1.purchase.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000219.step1.purchase.json#L9), [TD-TC-000219.step2.reversal.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000219.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-000219.step2.reversal.json line 22](../run_set_24_11_mastercard/test_data/TD-TC-000219.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `002191`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5187270512804249 / 0928` | [TD-TC-000219.step2.reversal.json line 14](../run_set_24_11_mastercard/test_data/TD-TC-000219.step2.reversal.json#L14), [TD-TC-000219.step2.reversal.json line 15](../run_set_24_11_mastercard/test_data/TD-TC-000219.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5187270512804249=0928. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-000219.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5187270512804249",
      "CardDiscretionaryBlockData": "0928",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "002191",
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

<details open><summary>Test data - expected, step 1: TD-TC-000219.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5187270512804249",
      "CardDiscretionaryBlockData": "0928",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "002191",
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

<details><summary>Test data - actual, step 2: TD-TC-000219.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5187270512804249",
      "CardDiscretionaryBlockData": "0928",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "7IYI8R",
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

<details open><summary>Test data - expected, step 2: TD-TC-000219.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5187270512804249",
      "CardDiscretionaryBlockData": "2809",  // INFO: the wire message sends AccountNumber '=' this value: 5187270512804249=0928; D-16: expiry as YYMM - the original's MMYY 0928 with month and year swapped (follow-on transaction, Section 10.1.8.2)
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('002191') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "7IYI8R",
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

<a id="tc-000271"></a>

### TC-000271 (BR1_TS6_TC25) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8020` (Purchase reversal), expected Response Code `1`.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 271](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L271) · **Every field against ATL105:** [Result_MD_Folder/TC-000271.md](Result_MD_Folder/TC-000271.md) · **Step-by-step guide:** [TC-000271-Manual-Validation.md](Manual%20Validation/TC-000271-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0431` | [TD-TC-000271.step2.reversal.json line 15](../run_set_24_11_mastercard/test_data/TD-TC-000271.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `3104` - the expiry as YYMM (the original's MMYY `0431` with month and year swapped), as every follow-on transaction sends it. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-000271.step1.purchase.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000271.step1.purchase.json#L9), [TD-TC-000271.step2.reversal.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000271.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-000271.step2.reversal.json line 22](../run_set_24_11_mastercard/test_data/TD-TC-000271.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `002711`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5195666765794765 / 0431` | [TD-TC-000271.step2.reversal.json line 14](../run_set_24_11_mastercard/test_data/TD-TC-000271.step2.reversal.json#L14), [TD-TC-000271.step2.reversal.json line 15](../run_set_24_11_mastercard/test_data/TD-TC-000271.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5195666765794765=0431. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-000271.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5195666765794765",
      "CardDiscretionaryBlockData": "0431",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "002711",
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

<details open><summary>Test data - expected, step 1: TD-TC-000271.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5195666765794765",
      "CardDiscretionaryBlockData": "0431",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "002711",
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

<details><summary>Test data - actual, step 2: TD-TC-000271.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5195666765794765",
      "CardDiscretionaryBlockData": "0431",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "TLEXI1",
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

<details open><summary>Test data - expected, step 2: TD-TC-000271.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5195666765794765",
      "CardDiscretionaryBlockData": "3104",  // INFO: the wire message sends AccountNumber '=' this value: 5195666765794765=0431; D-16: expiry as YYMM - the original's MMYY 0431 with month and year swapped (follow-on transaction, Section 10.1.8.2)
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('002711') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "TLEXI1",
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

<a id="tc-000948"></a>

### TC-000948 (BR1_TS29_TC2) - required segment 100 Standard Message Data Segment omitted

**Test name:** EMV Contact Chip Balance Inquiry required Standard Message Data Segment omitted → declined. **What the test does:** step 1 sends `` (?), expected Response Code `1`.

**Status:** `ready` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 948](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L948) · **Every field against ATL105:** [Result_MD_Folder/TC-000948.md](Result_MD_Folder/TC-000948.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Number of Segments does not match the segments sent | Test data defect | `` | [TD-TC-000948.json](../run_set_24_11_mastercard/test_data/TD-TC-000948.json) → `NumberofSegments` | 02 |
| C-07 | The 'different terminal' is a generated value not set up at BUYPASS | To confirm with BUYPASS / SME | `None` | [TD-TC-000948.json](../run_set_24_11_mastercard/test_data/TD-TC-000948.json) → `Standard Message Data Segment → TerminalIdentifier` | Use a second real terminal of the same merchant. |
| N-01 | Segment 100 is missing | Intended violation of a negative test (correct) | `(absent)` | TD-TC-000948.json | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Add Segment 100.`). |

<details><summary>Test data - actual, step 1: TD-TC-000948.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601169C01319F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26083B42EF29C49FF8E39F2701809F3303E0F0C89F34035E03029F3501229F36020C7A9F37045826F5469F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-000948.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601169C01319F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26083B42EF29C49FF8E39F2701809F3303E0F0C89F34035E03029F3501229F36020C7A9F37045826F5469F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-000949"></a>

### TC-000949 (BR1_TS11_TC1) - Required field EMV Chip Data Length sent empty

**Test name:** EMV Contact Chip Authorization Only Required field EMV Chip Data Length sent empty → declined. **What the test does:** step 1 sends `3020` (POS Authorization Only), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 949](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L949) · **Every field against ATL105:** [Result_MD_Folder/TC-000949.md](Result_MD_Folder/TC-000949.md) · **Step-by-step guide:** [TC-000949-Manual-Validation.md](Manual%20Validation/TC-000949-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Segment 130 length is wrong | Test data defect | `0054` | [TD-TC-000949.json line 7](../run_set_24_11_mastercard/test_data/TD-TC-000949.json#L7) → `EMV Request Data Segment → SegmentLength` | 0201 |
| Q-01 | The citation of the rule gives no ATL105 page | Citation issue | `spec_basis[2]` = `p.None: "EMV Chip Data Length: N max 3"` | test case record [test_cases.jsonl line 949](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L949) → `spec_basis[2]` | Cite the Chapter 13 page of the element and quote its ATL105 text word for word. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-000949.json line 51](../run_set_24_11_mastercard/test_data/TD-TC-000949.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=50DC092FB9A07197, 9F36=5352, 9F37=88E727C8, 95=8000008000` | [TD-TC-000949.json line 54](../run_set_24_11_mastercard/test_data/TD-TC-000949.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-000949.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000949.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | EMV Chip Data Length (Element 189) does not match the chip data | Intended violation of a negative test (correct) | `` | [TD-TC-000949.json line 53](../run_set_24_11_mastercard/test_data/TD-TC-000949.json#L53) → `EMV Request Data Segment → EMVChipDataLength` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `147`). |

<details><summary>Test data - actual, step 1: TD-TC-000949.json (click to expand)</summary>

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
      "AccountNumber": "5123862393198829",
      "CardDiscretionaryBlockData": "270420141363668",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "009491",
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
      "SegmentLength": "0054",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601019C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260850DC092FB9A071979F2701809F3303E0F0C89F34035E03029F3501229F360253529F370488E727C89F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-000949.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",  // D-09: 0201; I-01: recalculate: 070 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "020"
      },
      "AccountNumber": "5123862393198829",
      "CardDiscretionaryBlockData": "270420141363668",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "009491",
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
      "SegmentLength": "0054",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "",  // N-01: different from step None ('147') on purpose - the rule this negative test breaks; keep
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601019C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260850DC092FB9A071979F2701809F3303E0F0C89F34035E03029F3501229F360253529F370488E727C89F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-000952"></a>

### TC-000952 (BR1_TS175_TC1) - Required field Prompt Code omitted

**Test name:** SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined. **What the test does:** step 1 sends `` (?), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 952](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L952) · **Every field against ATL105:** [Result_MD_Folder/TC-000952.md](Result_MD_Folder/TC-000952.md) · **Step-by-step guide:** [TC-000952-Manual-Validation.md](Manual%20Validation/TC-000952-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `1030` | [TD-TC-000952.json line 12](../run_set_24_11_mastercard/test_data/TD-TC-000952.json#L12) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| D-09 | Table 005 value is not valid | Test data defect | `021` | [TD-TC-000952.json line 35](../run_set_24_11_mastercard/test_data/TD-TC-000952.json#L35) → `Variable Information Data Segment → VariableInformationSection[0]` | 021 |
| Q-01 | The citation of the rule gives no ATL105 page | Citation issue | `spec_basis[2]` = `p.None: "Prompt Code: AN max 4"` | test case record [test_cases.jsonl line 952](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L952) → `spec_basis[2]` | Cite the Chapter 13 page of the element and quote its ATL105 text word for word. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `VZ15598162001` | [TD-TC-000952.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000952.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5187745894117864` | [TD-TC-000952.json line 11](../run_set_24_11_mastercard/test_data/TD-TC-000952.json#L11) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Prompt Code is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-000952.json line 10](../run_set_24_11_mastercard/test_data/TD-TC-000952.json#L10) → `Standard Message Data Segment → PromptCode` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Prompt Code.`). |

<details><summary>Test data - actual, step 1: TD-TC-000952.json (click to expand)</summary>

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
      "AccountNumber": "5187745894117864",
      "CardDiscretionaryBlockData": "1030",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "01",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "009521",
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

<details open><summary>Test data - expected, step 1: TD-TC-000952.json (changed lines end with //)</summary>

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
      "AccountNumber": "5187745894117864",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "<Track 2 data after '=': 3010 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 3010 (YYMM), service code, discretionary data - from the client's test card
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "01",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "009521",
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

<a id="tc-000954"></a>

### TC-000954 (BR1_TS147_TC2) - Product Code contains a character outside its character type (N)

**Test name:** SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Product Code contains a character outside its character type (N) → declined. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 954](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L954) · **Every field against ATL105:** [Result_MD_Folder/TC-000954.md](Result_MD_Folder/TC-000954.md) · **Step-by-step guide:** [TC-000954-Manual-Validation.md](Manual%20Validation/TC-000954-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Product Code Data Segment: Segment Type is not 102 | Test data defect | `` | [TD-TC-000954.json line 6](../run_set_24_11_mastercard/test_data/TD-TC-000954.json#L6) → `Product Code Data Segment → SegmentType` | 102 |
| D-09 | Product Code Data Segment: Segment Length does not match the content | Test data defect | `014` | [TD-TC-000954.json line 7](../run_set_24_11_mastercard/test_data/TD-TC-000954.json#L7) → `Product Code Data Segment → SegmentLength` | 011 |
| Q-01 | The citation of the rule gives no ATL105 page | Citation issue | `spec_basis[2]` = `p.None: "Product Code: N max 3"` | test case record [test_cases.jsonl line 954](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L954) → `spec_basis[2]` | Cite the Chapter 13 page of the element and quote its ATL105 text word for word. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-000954.json line 62](../run_set_24_11_mastercard/test_data/TD-TC-000954.json#L62) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=9C429D5116F739E1, 9F36=1B76, 9F37=60F640EA, 95=8000008000` | [TD-TC-000954.json line 65](../run_set_24_11_mastercard/test_data/TD-TC-000954.json#L65) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `KC47645707001` | [TD-TC-000954.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000954.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Product Code Data Segment: Product Code breaks its Chapter 13 format | Intended violation of a negative test (correct) | `00#` | [TD-TC-000954.json line 32](../run_set_24_11_mastercard/test_data/TD-TC-000954.json#L32) → `Product Code Data Segment → ProductCode` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A value of type N with exactly 3 characters.`). |

<details><summary>Test data - actual, step 1: TD-TC-000954.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",
      "InformationByte": "0",
      "TerminalIdentifier": "KC47645707001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5170362418621378",
      "CardDiscretionaryBlockData": "271120133840651",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "009541",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Product Code Data Segment": {
      "SegmentType": "",
      "SegmentLength": "014",
      "ServiceLevel": "",
      "NumberofProducts": "",
      "ProductCode": "00#",
      "UnitofMeasure": "",
      "Quantity": "",
      "UnitPrice": "",
      "ProductAmount": ""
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601249C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26089C429D5116F739E19F2701809F3303E0F0C89F34035E03029F3501229F36021B769F370460F640EA9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-000954.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",  // D-09: 102
      "SegmentLength": "083",  // D-09: 011; I-01: recalculate: 070 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5170362418621378",
      "CardDiscretionaryBlockData": "271120133840651",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "009541",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Product Code Data Segment": {
      "SegmentType": "",
      "SegmentLength": "014",
      "ServiceLevel": "",
      "NumberofProducts": "",
      "ProductCode": "00#",  // N-01: different from step None ('A value of type N with exactly 3 characters.') on purpose - the rule this negative test breaks; keep
      "UnitofMeasure": "",
      "Quantity": "",
      "UnitPrice": "",
      "ProductAmount": ""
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601249C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26089C429D5116F739E19F2701809F3303E0F0C89F34035E03029F3501229F36021B769F370460F640EA9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-000030"></a>

### TC-000030 (BR1_TS1_TC36) - Valid flow: Purchase/Capture partially approved -> Purchase Reversal for the approved amount

**Test name:** EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `F`; step 2 sends `8020` (Purchase reversal), expected Response Code 0/2.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 30](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L30) · **Every field against ATL105:** [Result_MD_Folder/TC-000030.md](Result_MD_Folder/TC-000030.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | The EMV Request Data Segment (130) is missing | Test data defect | `(absent)` | TD-TC-000030.step2.void.json | Add Segment 130 with the EMV chip data. |
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `3005` | [TD-TC-000030.step2.void.json line 15](../run_set_24_11_mastercard/test_data/TD-TC-000030.step2.void.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| D-02 | Approval Number is not valid | Test data defect | `Z8SPSX` | [TD-TC-000030.step2.void.json line 23](../run_set_24_11_mastercard/test_data/TD-TC-000030.step2.void.json#L23) → `Standard Message Data Segment → ApprovalNumber` | A value that meets: Not sent on a purchase. |
| D-10 | Sequence Number 000301 is also used by TC-000030 step 1 | Test data defect | `000301` | [TD-TC-000030.step2.void.json line 22](../run_set_24_11_mastercard/test_data/TD-TC-000030.step2.void.json#L22) → `Standard Message Data Segment → SequenceNumber` | A unique Sequence Number per new transaction. |
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 2)` = `null` | test case record [test_cases.jsonl line 30](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L30) → `expected_response.response_code (step 2)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| Q-04 | The quote cited for p.87 comes from an unrelated section | Citation issue | `spec_basis[1]` = p.87: "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." | test case record [test_cases.jsonl line 30](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L30) → `spec_basis[1]` | Cite Section 10.1.2.1 Partial Approval Transaction, PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-000030.step1.purchase.json line 51](../run_set_24_11_mastercard/test_data/TD-TC-000030.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=400819D4C28A2A7C, 9F36=201B, 9F37=CC965CC9, 95=8000008000` | [TD-TC-000030.step1.purchase.json line 54](../run_set_24_11_mastercard/test_data/TD-TC-000030.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-000030.step1.purchase.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000030.step1.purchase.json#L9), [TD-TC-000030.step2.void.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000030.step2.void.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-05 | Step 1 needs a partial-approval test card | To confirm with BUYPASS / SME | `step 1 expected Response Code` = `null` | test case record [test_cases.jsonl line 30](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L30) → `step 1 expected Response Code` | Client to supply a partial-approval test card or simulator trigger (the test case is already 'needs_client_input'). |

<details><summary>Test data - actual, step 1: TD-TC-000030.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5108116058904727",
      "CardDiscretionaryBlockData": "300520108635138",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000301",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601049C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608400819D4C28A2A7C9F2701809F3303E0F0C89F34035E03029F3501229F3602201B9F3704CC965CC99F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-000030.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5108116058904727",
      "CardDiscretionaryBlockData": "300520108635138",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000301",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601049C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608400819D4C28A2A7C9F2701809F3303E0F0C89F34035E03029F3501229F3602201B9F3704CC965CC99F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-000030.step2.void.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "077",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "020"
      },
      "AccountNumber": "5108116058904727",
      "CardDiscretionaryBlockData": "3005",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "750",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000301",
      "ApprovalNumber": "Z8SPSX",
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

<details open><summary>Test data - expected, step 2: TD-TC-000030.step2.void.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "077",  // D-13/I-01: recalculate: 060 + length of the track data + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "020"
      },
      "AccountNumber": "5108116058904727",
      "CardDiscretionaryBlockData": "<Track 2 data after '=': 0530 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 0530 (YYMM), service code, discretionary data - from the client's test card
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "750",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000301",  // D-10: A unique Sequence Number per new transaction.
      "ApprovalNumber": "Z8SPSX",  // D-02: A value that meets: Not sent on a purchase.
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

<a id="tc-000437"></a>

### TC-000437 (BR1_TS11_TC21) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3020` (POS Authorization Only), expected Response Code `2`; step 2 sends `0020` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 437](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L437) · **Every field against ATL105:** [Result_MD_Folder/TC-000437.md](Result_MD_Folder/TC-000437.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-000437.step3.totals.json line 5](../run_set_24_11_mastercard/test_data/TD-TC-000437.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-000437.step1.auth-only.json line 51](../run_set_24_11_mastercard/test_data/TD-TC-000437.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=FD5CD1B0D2B9C851, 9F36=1E97, 9F37=1DEE3613, 95=8000008000` | [TD-TC-000437.step1.auth-only.json line 54](../run_set_24_11_mastercard/test_data/TD-TC-000437.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `MZ3AAYCX, QQND0U7W, TTHXJWLT` | [TD-TC-000437.step3.totals.json line 5](../run_set_24_11_mastercard/test_data/TD-TC-000437.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-000437.step1.auth-only.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000437.step1.auth-only.json#L9), [TD-TC-000437.step2.completion.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000437.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-000437.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `CC  ` | [TD-TC-000437.step3.totals.json line 5](../run_set_24_11_mastercard/test_data/TD-TC-000437.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5196663933849620 / 3202` | [TD-TC-000437.step2.completion.json line 14](../run_set_24_11_mastercard/test_data/TD-TC-000437.step2.completion.json#L14), [TD-TC-000437.step2.completion.json line 15](../run_set_24_11_mastercard/test_data/TD-TC-000437.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5196663933849620=3202. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-000437.step1.auth-only.json (click to expand)</summary>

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
      "AccountNumber": "5196663933849620",
      "CardDiscretionaryBlockData": "320220148087727",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "004371",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601169C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608FD5CD1B0D2B9C8519F2701809F3303E0F0C89F34035E03029F3501229F36021E979F37041DEE36139F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-000437.step1.auth-only.json (changed lines end with //)</summary>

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
      "AccountNumber": "5196663933849620",
      "CardDiscretionaryBlockData": "320220148087727",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "004371",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601169C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608FD5CD1B0D2B9C8519F2701809F3303E0F0C89F34035E03029F3501229F36021E979F37041DEE36139F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-000437.step2.completion.json (click to expand)</summary>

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
      "AccountNumber": "5196663933849620",
      "CardDiscretionaryBlockData": "3202",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "004371",
      "ApprovalNumber": "UYQ1F2",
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

<details open><summary>Test data - expected, step 2: TD-TC-000437.step2.completion.json (changed lines end with //)</summary>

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
      "AccountNumber": "5196663933849620",
      "CardDiscretionaryBlockData": "3202",  // INFO: the wire message sends AccountNumber '=' this value: 5196663933849620=3202
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "004371",
      "ApprovalNumber": "UYQ1F2",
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

<details><summary>Test data - actual, step 3: TD-TC-000437.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "MZ3AAYCX",
      "SoftwareVersion": "QQND0U7W",
      "FirmwareVersion": "TTHXJWLT",
      "SequenceNumber": "004372",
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

<details open><summary>Test data - expected, step 3: TD-TC-000437.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "MZ3AAYCX",
      "SoftwareVersion": "QQND0U7W",
      "FirmwareVersion": "TTHXJWLT",
      "SequenceNumber": "004372",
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

<a id="tc-000459"></a>

### TC-000459 (BR1_TS12_TC18) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3020` (POS Authorization Only), expected Response Code `2`; step 2 sends `0020` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 459](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L459) · **Every field against ATL105:** [Result_MD_Folder/TC-000459.md](Result_MD_Folder/TC-000459.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-000459.step3.totals.json line 5](../run_set_24_11_mastercard/test_data/TD-TC-000459.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-000459.step1.auth-only.json line 51](../run_set_24_11_mastercard/test_data/TD-TC-000459.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=9C226D62D54D309C, 9F36=C644, 9F37=FB0C1D1F, 95=8000008000` | [TD-TC-000459.step1.auth-only.json line 54](../run_set_24_11_mastercard/test_data/TD-TC-000459.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-04 | Contactless chip data reuses the contact tag set | Awaiting client input / run-time value | `22 tags, CVM 9F34 = 5E0302` | [TD-TC-000459.step1.auth-only.json line 54](../run_set_24_11_mastercard/test_data/TD-TC-000459.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `X48LR0B3, QGVEXCAB, PHPIJIKC` | [TD-TC-000459.step3.totals.json line 5](../run_set_24_11_mastercard/test_data/TD-TC-000459.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-000459.step1.auth-only.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000459.step1.auth-only.json#L9), [TD-TC-000459.step2.completion.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000459.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-000459.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `CC  ` | [TD-TC-000459.step3.totals.json line 5](../run_set_24_11_mastercard/test_data/TD-TC-000459.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5146178907925372 / 2811` | [TD-TC-000459.step2.completion.json line 14](../run_set_24_11_mastercard/test_data/TD-TC-000459.step2.completion.json#L14), [TD-TC-000459.step2.completion.json line 15](../run_set_24_11_mastercard/test_data/TD-TC-000459.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5146178907925372=2811. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-000459.step1.auth-only.json (click to expand)</summary>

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
      "AccountNumber": "5146178907925372",
      "CardDiscretionaryBlockData": "281120123601710",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "004591",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601039C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26089C226D62D54D309C9F2701809F3303E0F0C89F34035E03029F3501229F3602C6449F3704FB0C1D1F9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-000459.step1.auth-only.json (changed lines end with //)</summary>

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
      "AccountNumber": "5146178907925372",
      "CardDiscretionaryBlockData": "281120123601710",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "004591",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601039C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26089C226D62D54D309C9F2701809F3303E0F0C89F34035E03029F3501229F3602C6449F3704FB0C1D1F9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-000459.step2.completion.json (click to expand)</summary>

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
      "AccountNumber": "5146178907925372",
      "CardDiscretionaryBlockData": "2811",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "004591",
      "ApprovalNumber": "6VUWET",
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

<details open><summary>Test data - expected, step 2: TD-TC-000459.step2.completion.json (changed lines end with //)</summary>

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
      "AccountNumber": "5146178907925372",
      "CardDiscretionaryBlockData": "2811",  // INFO: the wire message sends AccountNumber '=' this value: 5146178907925372=2811
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "004591",
      "ApprovalNumber": "6VUWET",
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

<details><summary>Test data - actual, step 3: TD-TC-000459.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "X48LR0B3",
      "SoftwareVersion": "QGVEXCAB",
      "FirmwareVersion": "PHPIJIKC",
      "SequenceNumber": "004592",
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

<details open><summary>Test data - expected, step 3: TD-TC-000459.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "X48LR0B3",
      "SoftwareVersion": "QGVEXCAB",
      "FirmwareVersion": "PHPIJIKC",
      "SequenceNumber": "004592",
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

<a id="tc-000950"></a>

### TC-000950 (BR1_TS1_TC5) - NFC Payment Tokenization Data Segment (segment 123) omitted where p.688 requires it

**Test name:** EMV Contact Chip Purchase/Capture NFC Payment Tokenization Data Segment omitted where requires it → declined. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `1`.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 950](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L950) · **Every field against ATL105:** [Result_MD_Folder/TC-000950.md](Result_MD_Folder/TC-000950.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| C-02 | The rule this negative test claims to break is not in ATL105 | Test case defect | `test_objective` = `NFC Payment Tokenization Data Segment (segment 123) omitted where p.688 requires it`; expected Response Code `1`; `spec_basis[0]` = p.688: "Payment tokens must not have the same value as a cardholder PAN." | test case record [test_cases.jsonl line 950](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L950) → `test_objective` | Remove the test or rewrite it around a rule ATL105 states. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-000950.json line 51](../run_set_24_11_mastercard/test_data/TD-TC-000950.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=0708EBC206F84728, 9F36=857A, 9F37=79BD9760, 95=8000008000` | [TD-TC-000950.json line 54](../run_set_24_11_mastercard/test_data/TD-TC-000950.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-000950.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000950.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |

<details><summary>Test data - actual, step 1: TD-TC-000950.json (click to expand)</summary>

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
      "AccountNumber": "5158644613167836",
      "CardDiscretionaryBlockData": "311020127370826",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "009501",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601089C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26080708EBC206F847289F2701809F3303E0F0C89F34035E03029F3501229F3602857A9F370479BD97609F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-000950.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {  // C-02: no change to the request - what must change is the test (its premise and the expected decline); see the finding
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
      "AccountNumber": "5158644613167836",
      "CardDiscretionaryBlockData": "311020127370826",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "009501",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601089C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26080708EBC206F847289F2701809F3303E0F0C89F34035E03029F3501229F3602857A9F370479BD97609F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-000963"></a>

### TC-000963 (BR1_TS6_TC1) - EMV Request Data Segment (segment 130) omitted where p.162 requires it

**Test name:** Chip Fallback Purchase/Capture EMV Request Data Segment omitted where requires it → declined. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `1`.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 963](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L963) · **Every field against ATL105:** [Result_MD_Folder/TC-000963.md](Result_MD_Folder/TC-000963.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| C-02 | The rule this negative test claims to break is not in ATL105 | Test case defect | `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.162 requires it`; expected Response Code `1`; `spec_basis[0]` = p.162: "Regardless, a Fallback will occur whenever an EMV Certified solution cannot read or obtain a viable matching AID." | test case record [test_cases.jsonl line 963](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L963) → `test_objective` | Remove the test or rewrite it around a rule ATL105 states. |
| C-01 | Same request as TC-000248 (BR1_TS6_TC2) | Test case defect | `expected 1 vs 0` | TD-TC-000963.json vs TD-TC-000248.json | Make the request of the decline test different (decline test card, amount or simulator rule). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-000963.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000963.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |

<details><summary>Test data - actual, step 1: TD-TC-000963.json (click to expand)</summary>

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
      "AccountNumber": "5198296970195595",
      "CardDiscretionaryBlockData": "1229",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "009631",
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

<details open><summary>Test data - expected, step 1: TD-TC-000963.json (changed lines end with //)</summary>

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
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5198296970195595",
      "CardDiscretionaryBlockData": "1229",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "009631",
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

<a id="tc-000141"></a>

### TC-000141 (BR1_TS3_TC35) - Valid flow: Purchase/Capture partially approved -> Purchase Reversal for the approved amount

**Test name:** Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `F`; step 2 sends `8020` (Purchase reversal), expected Response Code 0/2.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 141](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L141) · **Every field against ATL105:** [Result_MD_Folder/TC-000141.md](Result_MD_Folder/TC-000141.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `2702` | [TD-TC-000141.step2.void.json line 15](../run_set_24_11_mastercard/test_data/TD-TC-000141.step2.void.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| D-02 | Approval Number is not valid | Test data defect | `EKP3ZN` | [TD-TC-000141.step2.void.json line 23](../run_set_24_11_mastercard/test_data/TD-TC-000141.step2.void.json#L23) → `Standard Message Data Segment → ApprovalNumber` | A value that meets: Not sent on a purchase. |
| D-11 | Table 005 value is not valid | Test data defect | `021` | [TD-TC-000141.step2.void.json line 27](../run_set_24_11_mastercard/test_data/TD-TC-000141.step2.void.json#L27) → `Variable Information Data Segment → VariableInformationSection[0]` | 021 |
| D-10 | Sequence Number 001411 is also used by TC-000141 step 1 | Test data defect | `001411` | [TD-TC-000141.step2.void.json line 22](../run_set_24_11_mastercard/test_data/TD-TC-000141.step2.void.json#L22) → `Standard Message Data Segment → SequenceNumber` | A unique Sequence Number per new transaction. |
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 2)` = `null` | test case record [test_cases.jsonl line 141](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L141) → `expected_response.response_code (step 2)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| Q-04 | The quote cited for p.87 comes from an unrelated section | Citation issue | `spec_basis[1]` = p.87: "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." | test case record [test_cases.jsonl line 141](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L141) → `spec_basis[1]` | Cite Section 10.1.2.1 Partial Approval Transaction, PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-000141.step1.purchase.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000141.step1.purchase.json#L9), [TD-TC-000141.step2.void.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000141.step2.void.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-05 | Step 1 needs a partial-approval test card | To confirm with BUYPASS / SME | `step 1 expected Response Code` = `null` | test case record [test_cases.jsonl line 141](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L141) → `step 1 expected Response Code` | Client to supply a partial-approval test card or simulator trigger (the test case is already 'needs_client_input'). |

<details><summary>Test data - actual, step 1: TD-TC-000141.step1.purchase.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5199493657477243",
      "CardDiscretionaryBlockData": "270210188509381",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "001411",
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

<details open><summary>Test data - expected, step 1: TD-TC-000141.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",  // I-01: recalculate: 070 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5199493657477243",
      "CardDiscretionaryBlockData": "270210188509381",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "001411",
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

<details><summary>Test data - actual, step 2: TD-TC-000141.step2.void.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "077",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "020"
      },
      "AccountNumber": "5199493657477243",
      "CardDiscretionaryBlockData": "2702",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "750",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "001411",
      "ApprovalNumber": "EKP3ZN",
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

<details open><summary>Test data - expected, step 2: TD-TC-000141.step2.void.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "077",  // D-13/I-01: recalculate: 060 + length of the track data + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "020"
      },
      "AccountNumber": "5199493657477243",
      "CardDiscretionaryBlockData": "<Track 2 data after '=': 0227 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 0227 (YYMM), service code, discretionary data - from the client's test card
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "750",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "001411",  // D-10: A unique Sequence Number per new transaction.
      "ApprovalNumber": "EKP3ZN",  // D-02: A value that meets: Not sent on a purchase.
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

<a id="tc-000343"></a>

### TC-000343 (BR1_TS7_TC44) - Response / oracle check: Purchase/Capture sending Merchant Supplementary Data -> Merchant Advice Code returned

**Test name:** Credential on File Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 343](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L343) · **Every field against ATL105:** [Result_MD_Folder/TC-000343.md](Result_MD_Folder/TC-000343.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049, 056` | [TD-TC-000343.json line 27](../run_set_24_11_mastercard/test_data/TD-TC-000343.json#L27) → `Variable Information Data Segment` | Add Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-000343.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000343.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0929` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |

<details><summary>Test data - actual, step 1: TD-TC-000343.json (click to expand)</summary>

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
      "AccountNumber": "5161527891760486",
      "CardDiscretionaryBlockData": "0929",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "003431",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "078",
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
          "VariableInformation": "071Y"
        },
        {
          "VariableInformationIndicator": "056",
          "VariableInformationLength": "008",
          "VariableInformation": "0904C101"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-000343.json (changed lines end with //)</summary>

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
      "AccountNumber": "5161527891760486",
      "CardDiscretionaryBlockData": "0929",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "003431",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {  // D-11: Add Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M').
      "SegmentType": "111",
      "SegmentLength": "078",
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
          "VariableInformation": "071Y"
        },
        {
          "VariableInformationIndicator": "056",
          "VariableInformationLength": "008",
          "VariableInformation": "0904C101"
        }
      ]
    }
  }
}
```

</details>

<a id="tc-000438"></a>

### TC-000438 (BR1_TS11_TC22) - Running total / state: Authorization Only approved -> Totals Request

**Test name:** EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3020` (POS Authorization Only), expected Response Code `2`; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 438](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L438) · **Every field against ATL105:** [Result_MD_Folder/TC-000438.md](Result_MD_Folder/TC-000438.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Card Label (Totals) is not valid | Test data defect | `AO  ` | [TD-TC-000438.step2.totals.json line 20](../run_set_24_11_mastercard/test_data/TD-TC-000438.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00001500, grand total 00000000` | [TD-TC-000438.step2.totals.json line 5](../run_set_24_11_mastercard/test_data/TD-TC-000438.step2.totals.json#L5) → `Totals Data Segment` | Leave out the AO bucket and send Grand Total 00000000 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-000438.step1.auth-only.json line 51](../run_set_24_11_mastercard/test_data/TD-TC-000438.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=B194A703F3683982, 9F36=99AE, 9F37=41E27C24, 95=8000008000` | [TD-TC-000438.step1.auth-only.json line 54](../run_set_24_11_mastercard/test_data/TD-TC-000438.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `V4D52HRH, 4PYV238Z, SETJSZHM` | [TD-TC-000438.step2.totals.json line 5](../run_set_24_11_mastercard/test_data/TD-TC-000438.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-000438.step1.auth-only.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000438.step1.auth-only.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |

<details><summary>Test data - actual, step 1: TD-TC-000438.step1.auth-only.json (click to expand)</summary>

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
      "AccountNumber": "5184181462205852",
      "CardDiscretionaryBlockData": "310720115388681",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "004381",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601289C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608B194A703F36839829F2701809F3303E0F0C89F34035E03029F3501229F360299AE9F370441E27C249F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-000438.step1.auth-only.json (changed lines end with //)</summary>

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
      "AccountNumber": "5184181462205852",
      "CardDiscretionaryBlockData": "310720115388681",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "004381",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601289C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608B194A703F36839829F2701809F3303E0F0C89F34035E03029F3501229F360299AE9F370441E27C249F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-000438.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "V4D52HRH",
      "SoftwareVersion": "4PYV238Z",
      "FirmwareVersion": "SETJSZHM",
      "SequenceNumber": "004382",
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

<details open><summary>Test data - expected, step 2: TD-TC-000438.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "V4D52HRH",
      "SoftwareVersion": "4PYV238Z",
      "FirmwareVersion": "SETJSZHM",
      "SequenceNumber": "004382",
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

<a id="tc-000972"></a>

### TC-000972 (BR1_TS3_TC1) - EMV Request Data Segment (segment 130) omitted where p.142 requires it

**Test name:** Magnetic Stripe Purchase/Capture EMV Request Data Segment omitted where requires it → declined. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `1`.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 972](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L972) · **Every field against ATL105:** [Result_MD_Folder/TC-000972.md](Result_MD_Folder/TC-000972.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| C-02 | The rule this negative test claims to break is not in ATL105 | Test case defect | `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.142 requires it`; expected Response Code `1`; `spec_basis[0]` = p.142: "F allback A llow ed?" | test case record [test_cases.jsonl line 972](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L972) → `test_objective` | Remove the test or rewrite it around a rule ATL105 states. |
| C-01 | Same request as TC-000110 (BR1_TS3_TC4) | Test case defect | `expected 1 vs 0` | TD-TC-000972.json vs TD-TC-000110.json | Make the request of the decline test different (decline test card, amount or simulator rule). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-000972.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000972.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |

<details><summary>Test data - actual, step 1: TD-TC-000972.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5159417392576181",
      "CardDiscretionaryBlockData": "300510138259706",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "009721",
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

<details open><summary>Test data - expected, step 1: TD-TC-000972.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {  // C-02: no change to the request - what must change is the test (its premise and the expected decline); see the finding
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",  // I-01: recalculate: 070 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5159417392576181",
      "CardDiscretionaryBlockData": "300510138259706",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "009721",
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

<a id="tc-000973"></a>

### TC-000973 (BR1_TS29_TC1) - Information Byte exactly at its documented maximum length (1 bytes) is accepted

**Test name:** EMV Contact Chip Balance Inquiry Information Byte exactly at its documented maximum length (1 bytes) is accepted → approved. **What the test does:** step 1 sends `E020` (Balance Inquiry), expected Response Code not stated.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 973](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L973) · **Every field against ATL105:** [Result_MD_Folder/TC-000973.md](Result_MD_Folder/TC-000973.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-15 | Information Byte is not valid | Test data defect | `A` | [TD-TC-000973.json line 8](../run_set_24_11_mastercard/test_data/TD-TC-000973.json#L8) → `Standard Message Data Segment → InformationByte` | A value that meets: 1 character: 'A' = not a valid code. |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 1 expected_response` = `null` | test case record [test_cases.jsonl line 973](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L973) → `step 1 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| Q-01 | The citation of the rule gives no ATL105 page | Citation issue | `spec_basis[2]` = `p.None: "Information Byte: AN max 1"` | test case record [test_cases.jsonl line 973](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L973) → `spec_basis[2]` | Cite the Chapter 13 page of the element and quote its ATL105 text word for word. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-000973.json line 51](../run_set_24_11_mastercard/test_data/TD-TC-000973.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=1FF743C2CD1132FB, 9F36=E33F, 9F37=30BDE296, 95=8000008000` | [TD-TC-000973.json line 54](../run_set_24_11_mastercard/test_data/TD-TC-000973.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-000973.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000973.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |

<details><summary>Test data - actual, step 1: TD-TC-000973.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "079",
      "InformationByte": "A",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "E",
        "CardType": "020"
      },
      "AccountNumber": "5144321361713734",
      "CardDiscretionaryBlockData": "280220187458174",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "009731",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601099C01319F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26081FF743C2CD1132FB9F2701809F3303E0F0C89F34035E03029F3501229F3602E33F9F370430BDE2969F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-000973.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "079",  // I-01: recalculate: 066 + length of the real Terminal Identifier
      "InformationByte": "A",  // D-15: A value that meets: 1 character: 'A' = not a valid code.
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "E",
        "CardType": "020"
      },
      "AccountNumber": "5144321361713734",
      "CardDiscretionaryBlockData": "280220187458174",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "009731",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601099C01319F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26081FF743C2CD1132FB9F2701809F3303E0F0C89F34035E03029F3501229F3602E33F9F370430BDE2969F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-000586"></a>

### TC-000586 (BR1_TS19_TC4) - Single rule broken: Mail/Phone Authorization Only -> Mail/Phone Purchase with Sequence Number not matching the original -> declined

**Test name:** Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `B020` (Mail/Phone Authorization Only), expected Response Code `2`; step 2 sends `6020` (Mail/Phone Purchase), expected Response Code `1`.

**Status:** `requires_review` · **AI result:** BLOCKED - Only after the client / run-time values are filled in · **Test case record:** [test_cases.jsonl line 586](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L586) · **Every field against ATL105:** [Result_MD_Folder/TC-000586.md](Result_MD_Folder/TC-000586.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-000586.step1.moto-auth-only.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000586.step1.moto-auth-only.json#L9), [TD-TC-000586.step2.completion.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000586.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-05 | Completion of a Mail/Phone Authorization Only: Transaction Type to confirm | To confirm with BUYPASS / SME | `6020` | [TD-TC-000586.step2.completion.json line 10](../run_set_24_11_mastercard/test_data/TD-TC-000586.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-000586.step2.completion.json line 22](../run_set_24_11_mastercard/test_data/TD-TC-000586.step2.completion.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `005861`). |
| V-01 | Card Discretionary Block Data is not valid | AI validator rule not applicable - value checked and correct | `0630` | [TD-TC-000586.step2.completion.json line 15](../run_set_24_11_mastercard/test_data/TD-TC-000586.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | This step completes the Authorization Only of step 1 (preauthorized Purchase/Capture). Credit completions send Account Number = YYMM (Section 10.1.8.2), which is what the file has; the AI rule treated the step as a new purchase. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5155255787735853 / 0630` | [TD-TC-000586.step2.completion.json line 14](../run_set_24_11_mastercard/test_data/TD-TC-000586.step2.completion.json#L14), [TD-TC-000586.step2.completion.json line 15](../run_set_24_11_mastercard/test_data/TD-TC-000586.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5155255787735853=0630. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-000586.step1.moto-auth-only.json (click to expand)</summary>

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
      "AccountNumber": "5155255787735853",
      "CardDiscretionaryBlockData": "0630",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "005861",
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

<details open><summary>Test data - expected, step 1: TD-TC-000586.step1.moto-auth-only.json (changed lines end with //)</summary>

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
      "AccountNumber": "5155255787735853",
      "CardDiscretionaryBlockData": "0630",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "005861",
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

<details><summary>Test data - actual, step 2: TD-TC-000586.step2.completion.json (click to expand)</summary>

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
      "AccountNumber": "5155255787735853",
      "CardDiscretionaryBlockData": "0630",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "ODWCD3",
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

<details open><summary>Test data - expected, step 2: TD-TC-000586.step2.completion.json (changed lines end with //)</summary>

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
      "AccountNumber": "5155255787735853",
      "CardDiscretionaryBlockData": "0630",  // INFO: the wire message sends AccountNumber '=' this value: 5155255787735853=0630
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('005861') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "ODWCD3",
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

<a id="tc-000111"></a>

### TC-000111 (BR1_TS3_TC5) - Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information

**Test name:** Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `needs_client_input` · **AI result:** BLOCKED - Only after the client / run-time values are filled in · **Test case record:** [test_cases.jsonl line 111](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L111) · **Every field against ATL105:** [Result_MD_Folder/TC-000111.md](Result_MD_Folder/TC-000111.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| Q-03 | The quote cited for p.153 is not word-for-word in ATL105 | Citation issue | `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` | test case record [test_cases.jsonl line 111](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L111) → `spec_basis[1]` | Quote the text exactly as it appears on the page. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-000111.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000111.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| C-08 | Same request as TC-000110 (BR1_TS3_TC4) | To confirm with BUYPASS / SME | `expected 0 vs 0` | TD-TC-000111.json vs TD-TC-000110.json | Check the difference on the device / in the response; optionally use another card. |

<details><summary>Test data - actual, step 1: TD-TC-000111.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5159417392576181",
      "CardDiscretionaryBlockData": "300510138259706",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "001111",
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

<details open><summary>Test data - expected, step 1: TD-TC-000111.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",  // I-01: recalculate: 070 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5159417392576181",
      "CardDiscretionaryBlockData": "300510138259706",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "001111",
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

<a id="tc-000633"></a>

### TC-000633 (BR1_TS21_TC8) - Running total / state: Merchandise Return approved -> Totals Request

**Test name:** EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `7020` (Merchandise return), expected Response Code 0/2; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** BLOCKED - Only after the client / run-time values are filled in · **Test case record:** [test_cases.jsonl line 633](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L633) · **Every field against ATL105:** [Result_MD_Folder/TC-000633.md](Result_MD_Folder/TC-000633.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 1 expected_response` = `null` | test case record [test_cases.jsonl line 633](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L633) → `step 1 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-000633.step1.return.json line 51](../run_set_24_11_mastercard/test_data/TD-TC-000633.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=A1412E1A904CD03C, 9F36=4CA5, 9F37=9403166C, 95=8000008000` | [TD-TC-000633.step1.return.json line 54](../run_set_24_11_mastercard/test_data/TD-TC-000633.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `EC1AYF6Q, ICIUZVQS, 73FB5C66` | [TD-TC-000633.step2.totals.json line 5](../run_set_24_11_mastercard/test_data/TD-TC-000633.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-000633.step1.return.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000633.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-06 | The totals do not match the transactions of the flow | To confirm with BUYPASS / SME | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-000633.step2.totals.json line 5](../run_set_24_11_mastercard/test_data/TD-TC-000633.step2.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS how a negative net amount is reported in the Totals Request. |

<details><summary>Test data - actual, step 1: TD-TC-000633.step1.return.json (click to expand)</summary>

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
      "AccountNumber": "5171099068413032",
      "CardDiscretionaryBlockData": "280820130561838",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "006331",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601079C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608A1412E1A904CD03C9F2701809F3303E0F0C89F34035E03029F3501229F36024CA59F37049403166C9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-000633.step1.return.json (changed lines end with //)</summary>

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
      "AccountNumber": "5171099068413032",
      "CardDiscretionaryBlockData": "280820130561838",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "006331",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601079C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608A1412E1A904CD03C9F2701809F3303E0F0C89F34035E03029F3501229F36024CA59F37049403166C9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-000633.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "EC1AYF6Q",
      "SoftwareVersion": "ICIUZVQS",
      "FirmwareVersion": "73FB5C66",
      "SequenceNumber": "006332",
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

<details open><summary>Test data - expected, step 2: TD-TC-000633.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "EC1AYF6Q",
      "SoftwareVersion": "ICIUZVQS",
      "FirmwareVersion": "73FB5C66",
      "SequenceNumber": "006332",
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

1. **Follow-on steps send the keyed card's expiry as MMYY instead of YYMM** - open [TC-000219](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L219) and read the test name and objective, then open [TD-TC-000219.step2.reversal.json line 15](../run_set_24_11_mastercard/test_data/TD-TC-000219.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData`: actual `0928`; expected: `CardDiscretionaryBlockData` = `2809` - the expiry as YYMM (the original's MMYY `0928` with month and year swapped), as every follow-on transaction sends it.
2. **Other negative tests that break a second rule besides the one under test** - open [TC-000948](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L948) and read the test name and objective, then open [TD-TC-000948.json](../run_set_24_11_mastercard/test_data/TD-TC-000948.json) → `NumberofSegments`: actual ``; expected: 02
3. **Card read from the chip or stripe, but the card data is only an MMYY expiry** - open [TC-000952](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L952) and read the test name and objective, then open [TD-TC-000952.json line 12](../run_set_24_11_mastercard/test_data/TD-TC-000952.json#L12) → `Standard Message Data Segment → CardDiscretionaryBlockData`: actual `1030`; expected: `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.
4. **Totals Request does not match the transactions of the flow** - open [TC-000437](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L437) and read the test name and objective, then open [TD-TC-000437.step3.totals.json line 5](../run_set_24_11_mastercard/test_data/TD-TC-000437.step3.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Count 00001, amount 00001500, grand total 00001500
5. **Negative tests whose premise is not in ATL105 - the expected decline is not justified** - open [TC-000950](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L950) and read the test name and objective, then open test case record [test_cases.jsonl line 950](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L950) → `test_objective`: actual `test_objective` = `NFC Payment Tokenization Data Segment (segment 123) omitted where p.688 requires it`; expected Response Code `1`; `spec_basis[0]` = p.688: "Payment tokens must not have the same value as a cardholder PAN."; expected: Remove the test or rewrite it around a rule ATL105 states.
6. **The Terminal Identifier is a generated placeholder, yet the test cases are marked ready** - open [TC-000219](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L219) and read the test name and objective, then open [TD-TC-000219.step1.purchase.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000219.step1.purchase.json#L9), [TD-TC-000219.step2.reversal.json line 9](../run_set_24_11_mastercard/test_data/TD-TC-000219.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821001`; expected: Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
7. **Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)** - open [TC-000030](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L30) and read the test name and objective, then open TD-TC-000030.step2.void.json: actual `(absent)`; expected: Add Segment 130 with the EMV chip data.
8. **Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply** - open [TC-000030](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L30) and read the test name and objective, then open [TD-TC-000030.step2.void.json line 23](../run_set_24_11_mastercard/test_data/TD-TC-000030.step2.void.json#L23) → `Standard Message Data Segment → ApprovalNumber`: actual `Z8SPSX`; expected: A value that meets: Not sent on a purchase.
9. **Sequence Number used twice for new transactions on the same terminal** - open [TC-000030](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L30) and read the test name and objective, then open [TD-TC-000030.step2.void.json line 22](../run_set_24_11_mastercard/test_data/TD-TC-000030.step2.void.json#L22) → `Standard Message Data Segment → SequenceNumber`: actual `000301`; expected: A unique Sequence Number per new transaction.
10. **Same request as another test case but a different expected result** - open [TC-000963](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L963) and read the test name and objective, then open TD-TC-000963.json vs TD-TC-000248.json: actual `expected 1 vs 0`; expected: Make the request of the decline test different (decline test card, amount or simulator rule).
11. **Positive boundary test: the value is not at the documented limit or is not a valid value** - open [TC-000973](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L973) and read the test name and objective, then open [TD-TC-000973.json line 8](../run_set_24_11_mastercard/test_data/TD-TC-000973.json#L8) → `Standard Message Data Segment → InformationByte`: actual `A`; expected: A value that meets: 1 character: 'A' = not a valid code.
12. **'Different terminal' negative tests use a terminal BUYPASS does not know** - open [TC-000948](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L948) and read the test name and objective, then open [TD-TC-000948.json](../run_set_24_11_mastercard/test_data/TD-TC-000948.json) → `Standard Message Data Segment → TerminalIdentifier`: actual `None`; expected: Use a second real terminal of the same merchant.
13. **Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed** - open [TC-000586](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L586) and read the test name and objective, then open [TD-TC-000586.step2.completion.json line 10](../run_set_24_11_mastercard/test_data/TD-TC-000586.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode`: actual `6020`; expected: Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0.
14. **EMV chip data is generated, not captured from a card or simulator** - open [TC-000949](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L949) and read the test name and objective, then open [TD-TC-000949.json line 51](../run_set_24_11_mastercard/test_data/TD-TC-000949.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum`: actual `2012091700000100000102171`; expected: Confirm the checksum of the host's current CA Public Key file before execution.
15. **Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)** - open [TC-000952](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L952) and read the test name and objective, then open [TD-TC-000952.json line 11](../run_set_24_11_mastercard/test_data/TD-TC-000952.json#L11) → `Standard Message Data Segment → AccountNumber`: actual `5187745894117864`; expected: Client to supply the value; recalculate the segment length when it is filled in.
16. **Expected Response Code not stated for a step, or several codes accepted** - open [TC-000030](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L30) and read the test name and objective, then open test case record [test_cases.jsonl line 30](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L30) → `expected_response.response_code (step 2)`: actual `expected_response.response_code (step 2)` = `null`; expected: State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
17. **Other points to confirm** - open [TC-000030](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L30) and read the test name and objective, then open test case record [test_cases.jsonl line 30](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L30) → `step 1 expected Response Code`: actual `step 1 expected Response Code` = `null`; expected: Client to supply a partial-approval test card or simulator trigger (the test case is already 'needs_client_input').
18. **Totals Request device versions are generated placeholders** - open [TC-000437](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L437) and read the test name and objective, then open [TD-TC-000437.step3.totals.json line 5](../run_set_24_11_mastercard/test_data/TD-TC-000437.step3.totals.json#L5) → `Totals Data Segment`: actual `MZ3AAYCX, QQND0U7W, TTHXJWLT`; expected: Use the versions of the certified device that runs the test.
19. **Totals: Authorization Only (AO) bucket after the flow** - open [TC-000437](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L437) and read the test name and objective, then open [TD-TC-000437.step3.totals.json line 5](../run_set_24_11_mastercard/test_data/TD-TC-000437.step3.totals.json#L5) → `Totals Data Segment`: actual `CC  `; expected: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
20. **Expiry format for stored credentials (entry mode 10) not stated** - open [TC-000343](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L343) and read the test name and objective, then open Card Discretionary Block Data (entry mode 10 steps): actual `0929`; expected: Confirm the expiry format for entry mode 10 with BUYPASS.
21. **Same request as another test case (difference only on the device / response side)** - open [TC-000111](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L111) and read the test name and objective, then open TD-TC-000111.json vs TD-TC-000110.json: actual `expected 0 vs 0`; expected: Check the difference on the device / in the response; optionally use another card.
22. **Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts** - open [TC-000633](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L633) and read the test name and objective, then open [TD-TC-000633.step2.totals.json line 5](../run_set_24_11_mastercard/test_data/TD-TC-000633.step2.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
23. **ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context** - open [TC-000949](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L949) and read the test name and objective, then open test case record [test_cases.jsonl line 949](../run_set_24_11_mastercard/test_cases/test_cases.jsonl#L949) → `spec_basis[2]`: actual `spec_basis[2]` = `p.None: "EMV Chip Data Length: N max 3"`; expected: Cite the Chapter 13 page of the element and quote its ATL105 text word for word.

## Summary for BA

**23 defects in 19 of the 19 test cases; 11 of them are high priority.**

Raised in the BA defect log:

- Negative tests whose premise is not in ATL105 - the expected decline is not justified - 3 test case(s) (BA review 19-11-2026 (Segment 108); also in 20-11 (21 test cases)).

Also found by the validator (high priority):

- Follow-on steps send the keyed card's expiry as MMYY instead of YYMM - 2 test case(s) (also in 20-11 (122 test cases)).
- Other negative tests that break a second rule besides the one under test - 4 test case(s) (also in 20-11 (8 test cases)).
- Card read from the chip or stripe, but the card data is only an MMYY expiry - 3 test case(s) (also in 20-11 (39 test cases)).
- Totals Request does not match the transactions of the flow - 3 test case(s) (also in 20-11 (38 test cases)).
- The Terminal Identifier is a generated placeholder, yet the test cases are marked ready - 18 test case(s) (also in 20-11 (1,478 test cases)).
- Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) - 4 test case(s) (also in 20-11 (3 test cases)).
- Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply - 2 test case(s) (new in this run (0 test cases in 20-11)).
- Sequence Number used twice for new transactions on the same terminal - 2 test case(s) (new in this run (0 test cases in 20-11)).
- Same request as another test case but a different expected result - 2 test case(s) (new in this run (0 test cases in 20-11)).
- Positive boundary test: the value is not at the documented limit or is not a valid value - 1 test case(s) (also in 20-11 (2 test cases)).

Medium and low priority: 'Different terminal' negative tests use a terminal BUYPASS does not know (1); Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed (1); EMV chip data is generated, not captured from a card or simulator (9); Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (1); Expected Response Code not stated for a step, or several codes accepted (4); Other points to confirm (4); Totals Request device versions are generated placeholders (4); Totals: Authorization Only (AO) bucket after the flow (2); Expiry format for stored credentials (entry mode 10) not stated (1); Same request as another test case (difference only on the device / response side) (1); Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (1); ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (7).

The risk is misleading test results and coverage, not a demonstrated host defect: the requests must match the scenario each test claims, and nothing can run before the real client values are supplied.

## The other parts of the run set

The run set also contains separately built parts. Each has its own defect sheet in the same layout (defects, every affected test case, actual and expected test data of representative test cases):

| Part | Build | Test cases | Test data files | AI result | Largest defect groups | Defect sheet |
|---|---|---:|---:|---|---|---|
| Data element validation part | `mastercard-credit-generated-22a9bc2f26` | 813 | 812 | FAIL 111 · BLOCKED 256 · REVIEW 442 · NOT CHECKED 4 | C-04 128, C-08 94, D-09 42, D-13 33, D-15 32, C-07 18 | [Data_Element_Validation_Defect_Sheet.md](Data_Element_Validation/Data_Element_Validation_Defect_Sheet.md) |
| Terminal & host operations part | `mastercard-credit-generated-6a83879d81` | 207 | 46 | FAIL 2 · BLOCKED 10 · REVIEW 30 · DEVICE 164 · NOT CHECKED 1 | C-04 23, C-08 13, D-01 1, D-09 1 | [Terminal_Host_Operations_Defect_Sheet.md](Terminal_Host_Operations/Terminal_Host_Operations_Defect_Sheet.md) |

Not checked field by field: 485 requests of request types the validator has no trained ATL105 rules for - Totals with Proprietary Data Load Request (112), Proprietary Data Load Request (86), Electronic Mail Request (75), CA Public Key File Load Request (56), TransArmor Key Load Request (47), Moneris Key Load Request (29), Table Load Request (29), Software Load Request (27), Date and Time Load Request (10), Phone Load Request (10), Communications Test Request (4). For these the validator checked only the test case level (status, expected response, citations, identical requests); their test data must be reviewed against their Chapter 11 / 12 layouts by hand.

## ATL105 v2026-5 compendium grounding

The validator quotes the ATL105 specification text of release 2026-5 (above). Every defect kind of this sheet is also linked to the rules of the BUYPASS ATL105 v2026-5 Reference Compendium (847 rules, recorded in `knowledge_base/atl105_knowledge.db`). **Basis** = the compendium rule states the requirement the defect checks; **related** = rules to read with the finding; **outside the compendium** = the requirement is in a chapter the compendium does not cover, so the 2026-5 text quoted above is the only basis. Each rule id below was checked against the knowledge base when this sheet was written.

| Defect id | Defect | Test cases in the run | Compendium basis (v2026-5) | Related rules | Outside the compendium |
|---|---|---:|---|---|---|
| D-16 | Follow-on step sends the keyed card's MMYY expiry instead of YYMM | 107 | - | ELEM-A-RULE-036, ELEM-A-RULE-016, ELEM-A-RULE-015 | The card data of a follow-on (reversal, time-out reversal, cancellation, void, completion) as YYMM is stated in ATL105 Chapter 10 (Sections 10.1.8.2 and 10.1.1.2 of release 2026-5), which the compendium does not cover; the validator quotes that text word for word. |
| D-09 | A negative test breaks more than the one rule it is meant to break | 7 | - | VARINFO-RULE-044, ELEM-A-RULE-112, CODE-RULE-033, ELEM-A-RULE-016 | - |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | 10 | ELEM-A-RULE-010, ELEM-A-RULE-036 | VARINFO-RULE-013, ELEM-A-RULE-012 | - |
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | 28 | CODE-RULE-052, CODE-RULE-053, SEG-RULE-058, SEG-RULE-059 | SEG-RULE-057 | - |
| C-02 | Negative test premise contradicts ATL105 (the rule it claims to break does not exist) | 3 | - | SEG-RULE-061, SEG-RULE-043 | - |
| I-01 | Terminal Identifier is a generated placeholder | 972 | - | ELEM-A-RULE-111, ELEM-A-RULE-112, SEG-RULE-008 | - |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | 14 | - | SEG-RULE-007, SEG-RULE-012, VARINFO-RULE-013, VARINFO-RULE-044, VARINFO-RULE-098, VARINFO-RULE-059, SEG-RULE-116 | - |
| D-02 | Optional Segment 100 fields filled with invalid values or with values whose conditions do not apply | 15 | ELEM-A-RULE-026, SEG-RULE-016, SEG-RULE-013, ELEM-A-RULE-054 | ELEM-A-RULE-025, ELEM-A-RULE-066 | - |
| D-10 | Sequence Number used twice for new transactions on the same terminal | 8 | SEG-RULE-011, ELEM-A-RULE-100 | ELEM-A-RULE-101 | - |
| C-01 | Same request as another test case but a different expected result | 2 | - | - | - |
| D-15 | Positive boundary test: the value is not at the documented limit or is not a valid value | 1 | - | - | - |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | 49 | - | ELEM-A-RULE-112, CODE-RULE-033, VARINFO-RULE-084 | - |
| S-05 | Other points to confirm | 80 | - | - | - |
| I-04 | EMV chip data is generated, not from a card / simulator | 282 | - | SEG-RULE-116, ELEM-B-RULE-083 | - |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | 279 | - | ELEM-A-RULE-090, ELEM-A-RULE-091, ELEM-A-RULE-092 | - |
| I-05 | Totals Request device versions are generated placeholders | 74 | - | SEG-RULE-055, SEG-RULE-056 | - |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | 103 | - | SEG-RULE-073, SEG-RULE-002 | - |
| C-08 | Same request as another test case (difference only on the device / response side) | 94 | - | - | - |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | 107 | - | CODE-RULE-024, VARINFO-RULE-060, ELEM-A-RULE-036, ELEM-A-RULE-016 | - |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | 10 | - | CODE-RULE-053, SEG-RULE-058 | - |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | 8 | - | CODE-RULE-052 | - |
| Q-01 | Quote not found in ATL105 or missing (generator note or other text cited as ATL105) | 23 | - | - | - |
| Q-02 | Quote is on a different page than cited | 1 | - | - | - |
| Q-03 | Quote is not word-for-word | 43 | - | - | - |
| Q-04 | Citation or device checkpoint from an unrelated section or document | 64 | - | - | - |

Basis rules, word for word from the compendium:

- **ELEM-A-RULE-010** (compendium p.79; spec p13-24, p13-31): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31"
- **ELEM-A-RULE-036** (compendium p.80; spec p13-32): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32"
- **CODE-RULE-052** (compendium p.292; spec p9-8): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8"
- **CODE-RULE-053** (compendium p.292; spec p9-8): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8"
- **SEG-RULE-058** (compendium p.39; spec p12-20): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)"
- **SEG-RULE-059** (compendium p.39; spec p12-20): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)"
- **ELEM-A-RULE-026** (compendium p.79; spec p13-28): "Approval Number present in a Purchase Request → treated as preauthorized; BUYPASS does not seek authorization. p13-28"
- **SEG-RULE-016** (compendium p.38; spec p12-8): "Seg 100 Local Date and Local Time (F16, Elem 49) -> 10 bytes, local date/time of the preauthorized transaction. (p12-8)"
- **SEG-RULE-013** (compendium p.38; spec p12-7): "Seg 100 PIN transaction using DUKPT -> Encrypted PIN Block Data (F8, Elem 33, max 36) = 16-20 byte KSN + 16-byte PIN block. (p12-7)"
- **ELEM-A-RULE-054** (compendium p.80; spec p13-42): "Encrypted PIN Block Data (33) AN ≤36 = KSN (16–20) + PIN block (16); DUKPT; required for debit/EBT; not for completion; FS inserted if absent. p13-42"
- **SEG-RULE-011** (compendium p.38; spec p12-7): "Seg 100 -> Sequence Number (F14, Elem 86, 6 bytes) is required and unique for the life of the transaction. (p12-7)"
- **ELEM-A-RULE-100** (compendium p.82; spec p13-69): "Sequence Number (86) N6, 000001–999999, unique per transaction, originated by device. p13-69"

### v2026-5 rule changes that touch this run

Segments sent by the run's requests: 100 (1,447), 102 (216), 105 (74), 111 (1,448), 130 (289). Appendix I tables sent in Segment 111: 003 (21), 004 (2), 005 (1,448), 006 (8), 007 (58), 013 (2), 014 (8), 017 (1), 018 (8), 028 (7), 029 (7), 030 (466), 031 (1,448), 032 (178), 039 (8), 040 (12), 041 (8), 042 (8), 049 (184), 056 (178), 060 (8), 072 (7), 073 (8), 082 (25).

12 rule(s) of these segments / tables are new or updated in v2026-5 - the AI review checks each one against the test data ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part A):

- **CODE-RULE-063** (compendium p.293; spec pAF-1, pI-88) [new in v2026-5]: "Incremental Auth (App AF): Seg 111 Table 082 Incremental Auth Data (Terminal Transaction Number, unique per terminal for each open IA) should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063). (new v2026-5) pAF-1, pI-88" - about segment 111
- **ELEM-B-RULE-140** (compendium p.215; spec p13-159) [new in v2026-5]: "Non-Fuel products in DS 102 (especially MasterCard Enhanced Fleet EMV) 243 identifies the Non-Fuel product measurement code; repeated for up to 10 Non-Fuel products; carried in Variable Information Data Segment (DS 111) Table ID 78, sub-table ID 14 (new v2026-5) p13-159" - about segment 111
- **VARINFO-RULE-188** (compendium p.262; spec pI-81) [new in v2026-5]: "Table 078 → total ≤999; every product code in 078 also present in Product Code Data Segment 102; applicable taxes already included in Standard Segment Transaction Amount (new v2026-5) pI-81" - about segment 102
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [new in v2026-5]: "Table 032 sub-table 11 → Reserved; not interpreted as Online Refund/Refund Authorization Indicator (new v2026-5) pI-27" - about info table I-032
- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [new in v2026-5]: "Table 082 → TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes (new v2026-5) pI-88" - about info table I-082
- **VARINFO-RULE-197** (compendium p.263; spec pI-88) [new in v2026-5]: "Visa/MasterCard/Amex → Table 082 optional (highly encouraged with Table 063); absence not an error (new v2026-5) pI-88" - about info table I-082
- **ADDINFO-RULE-046** (compendium p.264; spec pK-26) [updated in v2026-5]: "Visa Fleet EMV 2.0 or MasterCard Enhanced Fleet EMV + I-049/18 = 2/3 + network returns → Table 034 (≤32); I-049/18 = 0/1 or absent → not returned (updated v2026-5) pK-26" - about info table I-049
- **ADDINFO-RULE-051** (compendium p.264; spec pK-31) [updated in v2026-5]: "MasterCard/Maestro + I-049/22 = Y → Table 038 Transaction Link ID (ans, 22, special characters allowed); otherwise absent (updated v2026-5) pK-31" - about info table I-049
- **ADDINFO-RULE-058** (compendium p.265; spec pK-30–pK-31) [new in v2026-5]: "Table 039 returned only when request had I-049/26; Table Length 001; value ∈ {1,2,3} (new v2026-5) pK-30–pK-31" - about info table I-049
- **ADDINFO-RULE-061** (compendium p.265; spec pK-33) [new in v2026-5]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y (new v2026-5) pK-33" - about info table I-049
- **ADDINFO-RULE-057** (compendium p.264; spec pK-30, pI-78–pI-79) [new in v2026-5]: "Table 038 received → merchant retains TLID and sends it in I-072 on subsequent MasterCard/Maestro txns (new v2026-5) pK-30, pI-78–pI-79" - about info table I-072
- **VARINFO-RULE-184** (compendium p.262; spec pI-78–pI-79) [new in v2026-5]: "Subsequent MasterCard/Maestro txn whose original response contained K-038 → Table 072 carries the retained TLID (ans, ≤22, special characters allowed) (new v2026-5) pI-78–pI-79" - about info table I-072

Also new or updated, but about other card brands or networks only (not checked for a MasterCard Credit run): VARINFO-RULE-195, ADDINFO-RULE-060, ADDINFO-RULE-062, ADDINFO-RULE-063.

Retired in v2026-5 and never used as a basis: VARINFO-RULE-063, VARINFO-RULE-160 (Online Refund - Table 032 sub-table 11 and Appendix X are Reserved).

## AI review (Copilot) - recorded in the ATL105 knowledge base

<!-- ATL105-KB:AI-REVIEW:BEGIN -->
Run key `run_set_24_11_mastercard:main:20261125-183353-e77f1d` - 57 result(s) recorded by the AI / SME review between 2026-11-25T18:45 and 2026-11-25T21:33: REJECTED 27 · COMPLIANT 11 · CONFIRMED 11 · NEW_DEFECT 4 · NEEDS_SME 4. Every rule id and quote was checked against the ATL105 v2026-5 compendium when it was recorded (`add-finding` refuses anything else); corrected results are replaced by their correction.

| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | Rationale | By |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `744f65a3` | **NEW_DEFECT** | TC-000226 | D-11 | Variable Information Data Segment -> Table 082 Incremental Auth Data (Variable Information Length / Variable Information) | `Table 082 length 001, data 'E' (sidecar: awaiting_client_value stand-in)` | Table 082 length 004 carrying a 4-digit numeric Terminal Transaction Number (N4) | CODE-RULE-063 | high | All 25 Incremental Auth test cases of the main run (e.g. TC-000224, TC-000225, TC-000226, TC-000025, TC-000026) send Table 082 with length 001 and a one-character value (W, E, R, B, 1, 2, 0, P, 8, A, H, L, U); the I-082 layout fixes the table length at 004 with an N4 Terminal Transaction Number. The | copilot |
| 2 | `c74d48b5` | **COMPLIANT** | TC-000808 | NONE | Product Code Data Segment 102; Segment 111 Table 078 sub-table 14 (Element 243) | `216 main requests send Segment 102 with product code 400 (General merchandise) on MasterCard credit cards (card type 020` | Element 243 in Table 078 sub-table 14 for MasterCard Enhanced Fleet EMV non-fuel products | ELEM-B-RULE-140 | medium | The run has no MasterCard Enhanced Fleet transaction: Segment 102 is sent at petroleum merchants with a MasterCard credit card, and Table 078 is defined for Visa fleet line items and MasterCard Enhanced Fleet non-fuel products, so the absence of Table 078 / Element 243 does not break the rule. Eleme | copilot |
| 3 | `87dede06` | **COMPLIANT** | TC-000808 | NONE | Segment 111 Table 078 Line Item | `no test data file of the run set (main 1,522, DE 812, TH 46) sends Table 078; Segment 102 is sent in 216 main requests w` | only when Table 078 is sent: total up to 999 and each of its product codes also in Segment 102 | VARINFO-RULE-188 | high | The rule applies only to requests that send Table 078; none of the run set's requests does, so none can break it. | copilot |
| 4 | `47a324d5` | **COMPLIANT** | TC-000023 | NONE | Segment 111 Table 032 POS Additional Information Indicator, sub-table 11 | `Table 032 is sent in 178 main requests, always sub-table 08 only ('08001C' x170, '08001I' x8); DE TC-001228 sends '08001` | sub-table 11 not used (Reserved in v2026-5) | VARINFO-RULE-167 | high | No request of the run set sends Table 032 sub-table 11, the former Online Refund indicator, so no test relies on the retired meaning. | copilot |
| 5 | `1a2a761c` | **COMPLIANT** | TC-000225 | NONE | Segment 111 Table 082 Terminal Transaction Number | `the 10 MERCHANT 01 originals carry 10 different values (W, 2, R, 0, E, B, 8, P, 1, A); each incremental / completion tes` | one Terminal Transaction Number per original, repeated on its incremental / completion transactions | VARINFO-RULE-196 | medium | The pattern of the stand-in values meets the rule; the values themselves are not 4-digit numbers (recorded as a new defect under CODE-RULE-063) and the real number is awaited from the client / simulator. The SAMPLE Petroleum and Hospitality incremental / completion tests have no original in the run, | copilot |
| 6 | `d65891f3` | **COMPLIANT** | (run) | NONE | Segment 111 Table 082 / Table 063 | `Table 082 is sent only on the 25 Incremental Auth test cases; Table 063 is never sent; no test case of main, DE or TH tr` | Table 082 optional for MasterCard | VARINFO-RULE-197 | high | No test case expects a decline or error for a missing Table 082; sending it only on the Incremental Auth tests is allowed for MasterCard, and Table 063 is only encouraged, not required. | copilot |
| 7 | `c46e98d7` | **COMPLIANT** | TC-000051 | NONE | Segment 111 Table 049 sub-table 18 (request) / Appendix K Table 034 (response) | `Table 049 is sent in 184 main requests with sub-table 02 ('021C' x168, '021M' x1), 07 ('071Y' x8) or 22 ('221Y' x7); DE ` | Table 034 not expected without I-049 sub-table 18 = 2 or 3 on a fleet transaction | ADDINFO-RULE-046 | high | No request sends the purchase restriction method and no test case expects the host-based purchase restriction table, which the rule ties to Visa Fleet EMV 2.0 / MasterCard Enhanced Fleet EMV; this run is MasterCard credit. | copilot |
| 8 | `b4aa32e2` | **COMPLIANT** | TC-000108 | NONE | Segment 111 Table 049 sub-table 22 (request) / Segment 112 Table 038 (response) | `TC-000108 step 1 (MasterCard, card type 020) sends Table 049 '221Y'; step 2 sends the returned value in Table 072 (sidec` | I-049 sub-table 22 = Y on the MasterCard original to receive Table 038 | ADDINFO-RULE-051 | high | All 7 Transaction Link flows ask for the Transaction Link ID with I-049 sub-table 22 = Y on a MasterCard original, as the rule requires, and use the returned Table 038 in their follow-on step. | copilot |
| 9 | `72fe1baf` | **COMPLIANT** | TC-000051 | NONE | Segment 111 Table 049 sub-table 26 (request) / Appendix K Table 039 (response) | `sub-table 26 is never sent (Table 049 carries only sub-tables 02, 07 and 22) and no test case expects the Transaction Li` | Appendix K Table 039 expected only after I-049 sub-table 26 | ADDINFO-RULE-058 | high | No request asks for the Transaction Link Action Indicator and no test case expects it in the response. The request Table 039 that 8 main requests send is Appendix I Fraud Enhanced Data, a different table. | copilot |
| 10 | `95ed5141` | **COMPLIANT** | TC-000051 | NONE | Segment 111 Table 049 sub-table 27 (request) / Appendix K Table 045 (response) | `sub-table 27 is never sent and no test case expects Applied Special Service data (Table 045)` | Table 045 expected only after I-049 sub-table 27 = Y | ADDINFO-RULE-061 | high | No request sends I-049 sub-table 27 and no test case expects the Applied Special Service data in the response, so nothing contradicts the rule. | copilot |
| 11 | `d6f1e497` | **COMPLIANT** | TC-000108 | NONE | Segment 111 Table 072 Transaction Link Identifier (follow-on step) | `step 2 of the 7 Transaction Link flows (reversal, Mail/Phone reversal, cancellation, completion, void of return) sends T` | the Transaction Link ID of the original response sent in Table 072 on the subsequent transaction | ADDINFO-RULE-057 | high | Each follow-on step of the 7 flows carries Table 072 and its sidecar maps it to the Table 038 value of the step 1 response, so the identifier is retained and sent as the rule requires. | copilot |
| 12 | `92b98916` | **COMPLIANT** | TC-000108 | NONE | Segment 111 Table 072 Transaction Link Identifier | `Table 072 length 022, '5GTJF7MQILJ4UAOJ3HYJ5E' (format-valid stand-in, sidecar runtime_link)` | ans, up to 22 characters: the identifier returned in Appendix K Table 038 | VARINFO-RULE-184 | high | The stand-in is 22 alphanumeric characters, within the ans 22 layout, and is declared as the run-time link to the original response's Table 038; the harness replaces it at run time. | copilot |
| 13 | `385f06e2` | **CONFIRMED** | TC-000219 | D-16 (FIELD_12) | TD-TC-000219.step2.reversal.json -> Standard Message Data Segment -> CardDiscretionaryBlockData | `0928 (the keyed original's MMYY, repeated on the Purchase Reversal)` | 2809 (expiry as YYMM) | - | high | Step 2 is a Purchase Reversal (Transaction Type 8) of a keyed purchase; release 2026-5 Sections 10.1.8.2 and 10.1.1.2 (quoted in this sheet) send a follow-up as Account Number = YYMM, so '0928' read as YYMM is month 28. The requirement is outside the compendium (G-09), and the recorded BA guidance k | copilot |
| 14 | `b95e750e` | **CONFIRMED** | TC-000948 | D-09 (NUMBER_OF_SEGMENTS) | TD-TC-000948.json -> Number of Segments (Element 63) | `element absent: the header carries only the Message Format Version Identifier` | Number of Segments present (02 for the two segments sent) | ELEM-A-RULE-069 | high | The negative test is meant to break only the presence of Segment 100, but the request also leaves out Number of Segments, which must follow the Message Format Version Identifier; a decline could come from either deviation. | copilot |
| 15 | `9d4358eb` | **REJECTED** | TC-000030 | D-13 (FIELD_12) | TD-TC-000030.step2.void.json -> Standard Message Data Segment -> CardDiscretionaryBlockData | `3005 = the YYMM of step 1's Track 2 data 300520108635138` | truncated Track 2 on a follow-up: Account Number = YYMM | - | high | Step 2 is a Purchase reversal/void (Transaction Type 8) of the chip-read purchase, not a new card read; release 2026-5 Section 10.1.1.2 (quoted in this sheet for D-16) has all follow-up transactions use truncated Track 2, and '3005' is exactly that. The same holds for the other follow-on D-13 findin | copilot |
| 16 | `8c7ea0eb` | **CONFIRMED** | TC-000437 | D-01 (TOTALS_FLOW_MISMATCH) | TD-TC-000437.step3.totals.json -> Totals Data Segment (CC bucket, Grand Total) | `CC count 00001, amount 00000000, Grand Total 00000000 (declared awaiting_client_value stand-ins)` | CC count 00001, amount 00001500, Grand Total 00001500 | CODE-RULE-052 | high | Step 2 completes the Authorization Only with a Purchase/Capture of 15.00 (Transaction Type 0 = purchase / preauthorized completion), which adds one transaction and 15.00; the Authorization Only stays out of the grand total. A count of 1 with amount 0 cannot come from this flow; the sidecar declares  | copilot |
| 17 | `b815a8ce` | **REJECTED** | TC-000030 | D-11 (SEG130_MISSING) | TD-TC-000030.step2.void.json (Segment 130) | `step 2 Purchase Reversal (Transaction Type 8) sent as a Financial Transaction Request without Segment 130` | Segment 130 not required on the reversal | SEG-RULE-115 | high | Segment 130 belongs to the EMV Financial Transaction Request; step 2 is a Purchase reversal/void, and release 2026-5 Section 10.14.2.4 (EMV Processing Requirements, quoted in this sheet) states that EMV data is not required on Reversal transactions. The same applies to the other SEG130_MISSING findi | copilot |
| 18 | `70e5edf7` | **REJECTED** | TC-000030 | D-02 (FIELD_5) | TD-TC-000030.step2.void.json -> Standard Message Data Segment -> ApprovalNumber | `Z8SPSX on the Purchase Reversal (Transaction Type 8); sidecar runtime_link to the step 1 response` | the original purchase's Approval Number (required on reversals) | ELEM-A-RULE-025 | high | Step 2 is a Purchase reversal/void, not a purchase, and the Approval Number is required there to match the original, so the finding's premise (a purchase made preauthorized) does not apply. All 8 FIELD_5 findings of this D-02 group are this case (step 2 of TC-000030, 084, 141, 186, 231, 281, 329, 37 | copilot |
| 19 | `0215d169` | **REJECTED** | TC-000030 | D-10 (X_SEQ_DUPLICATE) | TD-TC-000030.step2.void.json -> Standard Message Data Segment -> SequenceNumber | `000301, the same as step 1 (the purchase it reverses)` | the original's Sequence Number 000301 | ELEM-A-RULE-101 | high | Step 2 is a Purchase reversal/void of step 1, not a new transaction; ATL105 requires it to carry the original's Sequence Number, which it does. All 8 D-10 findings of the run are this case (step 2 of the 8 reversal/void flows). | copilot |
| 20 | `889827af` | **CONFIRMED** | TC-000963 | C-01 (X_SAME_REQUEST_DIFFERENT_OUTCOME) | TD-TC-000963.json vs TD-TC-000248.json | `identical requests apart from the Sequence Number (chip fallback, Table 005 791, same card and amount); TC-000963 expect` | the negative test sends a request that differs from the approved happy path | - | high | The negative test claims Segment 130 is missing where required, but the approved happy path TC-000248 sends exactly the same message, so the two expected results contradict each other. | copilot |
| 21 | `8ead8258` | **CONFIRMED** | TC-000973 | D-15 (FIELD_44) | TD-TC-000973.json -> Standard Message Data Segment -> InformationByte | `A` | 0 (or 1 / ?) | ELEM-A-RULE-063 | high | The positive boundary test expects the request to be accepted but sends 'A', which is not a valid Information Byte, so it tests an invalid value instead of the boundary. | copilot |
| 22 | `6be7e599` | **REJECTED** | TC-000948 | C-07 (X_NEG_RANDOM_TERMINAL) | TD-TC-000948.json -> Standard Message Data Segment -> TerminalIdentifier | `no Terminal Identifier: Segment 100 is deliberately omitted (method deliberate_violation_missing_segment)` | no 'different terminal' check applies | - | high | TC-000948 is a 'Segment 100 omitted' negative test, not a 'different terminal' test; the validator read the absent Terminal Identifier as a generated terminal. The intended violation must not be reported (G-08). | copilot |
| 23 | `7d9aae3e` | **NEEDS_SME** | TC-000586 | S-05 (X_MOTO_COMPLETION_CODE) | TD-TC-000586.step2.completion.json -> Standard Message Data Segment -> PromptCode | `6020: Transaction Type 6 completes the Mail/Phone Authorization Only (B) of step 1` | the Transaction Type that completes a Mail/Phone Authorization Only (6 or 0), to confirm with BUYPASS | - | medium | Appendix G defines 0 as POS purchase / preauthorized completion and 6 as Mail/Telephone order, and names no completion code for a Mail/Phone Authorization Only; the test case raises the same SME question. | copilot |
| 24 | `b0997b66` | **CONFIRMED** | TC-000030 | C-04 (EXPECTED_RESPONSE_OPEN) | test case expected_response.response_code (step 2) | `any of 0, 2 for the Purchase Reversal` | one expected Response Code for an approved Purchase Reversal, from BUYPASS or a reference run | - | medium | Element 83 defines 0 Approved - Purchase/Capture and 2 Approved - Authorization only; 2 does not fit a purchase reversal and the spec names no reversal-specific code, so the test cannot pass or fail on one stated code until BUYPASS confirms it. | copilot |
| 25 | `440e558f` | **CONFIRMED** | TC-000030 | S-05 (PARTIAL_APPROVAL_PRECONDITION) | test case step 1 expected Response Code | `F (partial approval) expected with Partial Approval Indicator 1 and amount 1500` | a client partial-approval test card or simulator rule | - | high | Response Code F needs the network to approve less than the requested 15.00, which only a client test card or simulator rule can produce; the test case lists the same open item and is correctly needs_client_input. | copilot |
| 26 | `4110de33` | **CONFIRMED** | TC-000111 | C-08 (X_SAME_REQUEST) | TD-TC-000111.json vs TD-TC-000110.json | `identical requests apart from the Sequence Number (same card, Table 005 901, Table 031 12); both expect 0` | the 'with Table 005' variant differs from the happy path, or one of the two is dropped | - | high | Every request of the run sends Table 005, so the variant that claims to send it sends exactly what the happy path sends; what makes the two tests different is not in the message. | copilot |
| 27 | `6a5be247` | **NEEDS_SME** | TC-000343 | S-01 (COF_EXPIRY_FORMAT) | TD-TC-000343.json -> Standard Message Data Segment -> CardDiscretionaryBlockData (entry mode 10) | `0929 (MMYY) with Table 005 101 (credential on file)` | MMYY or YYMM for a stored credential, to confirm with BUYPASS | ELEM-A-RULE-036 | medium | The compendium states MMYY for manually keyed cards and limits entry mode 10 to subsequent stored-credential transactions (CODE-RULE-024), but says nothing about the expiry format of a stored credential; the Chapter 10 storage format YYMM may also apply. | copilot |
| 28 | `bac02700` | **NEEDS_SME** | TC-000437 | S-02 (TOTALS_AO_BUCKET) | TD-TC-000437.step3.totals.json -> Totals Data Segment (AO bucket) | `only the CC bucket is sent after Authorization Only + completion` | AO bucket present or absent after the completion, to confirm with BUYPASS | CODE-RULE-053 | medium | The compendium keeps AO out of the grand total and says cancellations subtract from AO, but does not say whether a completed Authorization Only stays in the AO bucket. | copilot |
| 29 | `23d8fcd3` | **NEEDS_SME** | TC-000633 | S-06 (TOTALS_NEGATIVE_NET) | TD-TC-000633.step2.totals.json -> Totals Data Segment | `CC count 00001, amount 00000000, Grand Total 00000000 (declared device-total stand-ins)` | a net of minus 15.00 after the Merchandise Return; its representation to confirm with BUYPASS | - | medium | A Merchandise Return adds to the count and subtracts from the amount, so the bucket nets to minus 15.00, but Card Type Total Amount is an unsigned 8-digit amount and the compendium defines no sign; the AI team flagged the same gap. | copilot |
| 30 | `b8a1f4a2` | **CONFIRMED** | TC-000050 | I-12 | TD-TC-000050.json -> Standard Message Data Segment -> AccountNumber / CardDiscretionaryBlockData | `5117992295665209 and 300420134400200 = the sidecar sentValues (awaiting_client_value, replaced by the client outcome tes` | the client's issuer-decline test card | - | high | The sidecar declares both fields with exactly these values as awaiting client values and the test case leaves them to the client, so the difference from the test case is by design (delivery contract): an awaiting value, not a defect. | copilot |
| 31 | `44396aa1` | **CONFIRMED** | TC-000040 | I-12 | TD-TC-000040.json -> Standard Message Data Segment -> EncryptedPINBlockData | `GXWVN0RQQZUCJ8HLEOT9P8UB4D62JP2ZOQEG = the sidecar sentValue (awaiting_client_value)` | DUKPT KSN + PIN block from the client's online-PIN test card and key | - | high | The sidecar declares the PIN block with this exact value as an awaiting client value; the test case leaves it to the client, so reporting it as test data differing from the test case is not a defect. | copilot |
| 32 | `3f01a1db` | **REJECTED** | TC-000030 | D-02 (FIELD_5) | TD-TC-000030.step2.void.json -> Standard Message Data Segment -> ApprovalNumber | `Z8SPSX, a 6-character runtime_link stand-in for the step 1 Approval Number, on a Purchase Reversal` | the original's Approval Number on the reversal | ELEM-A-RULE-025 | high | The kept finding is wrong whatever the substituted value: step 2 is a Purchase reversal/void (Transaction Type 8), where the Approval Number is required, and the stand-in has the element's 6-character layout. | copilot |
| 33 | `9da58634` | **REJECTED** | TC-000040 | D-02 (X_PIN_BLOCK_FORMAT) | TD-TC-000040.json -> Standard Message Data Segment -> EncryptedPINBlockData | `36 characters (AN), declared awaiting_client_value` | the client's DUKPT KSN + PIN block (20 + 16 characters) | SEG-RULE-013 | medium | The stand-in has the element's own layout (AN, 36 characters = a 20-character KSN + a 16-character PIN block); whether it is a real DUKPT block depends only on the value the client supplies, and neither the compendium nor the 2026-5 Element 33 text asks more of it. The finding's own text gives 36 ch | copilot |
| 34 | `08f2f260` | **CONFIRMED** | TC-000950 | C-02 (X_NEG_PREMISE) | test case premise: NFC Payment Tokenization Data Segment (123) omitted | `EMV contact chip purchase with a clear MasterCard PAN, no token, DSRP or TAVV data; Segment 123 not sent; decline (1) ex` | no decline premise: Segment 123 is not required here | SEG-RULE-107, SEG-RULE-108 | high | Segment 123 is required only for tokenized transactions and for MasterCard Token, DSRP or Visa TAVV data; this purchase has none, so leaving Segment 123 out is correct and the expected decline has no ATL105 basis. | copilot |
| 35 | `39d49736` | **REJECTED** | TC-000084 | D-10 (X_SEQ_DUPLICATE) | Standard Message Data Segment -> SequenceNumber | `` | the Sequence Number of the step 1 original, as sent | ELEM-A-RULE-101 | high | Step 2 is the Purchase reversal/void (Prompt Code 8020, Transaction Type 8) of the step 1 Purchase/Capture (Prompt Code 0020) on the same terminal and repeats its Sequence Number, as Element 86 requires for a purchase reversal/void (ATL105 2026-3, PDF p.402). No other test data file of the run uses  | copilot |
| 36 | `f3fd0791` | **REJECTED** | TC-000141 | D-10 (X_SEQ_DUPLICATE) | Standard Message Data Segment -> SequenceNumber | `` | the Sequence Number of the step 1 original, as sent | ELEM-A-RULE-101 | high | Same as TC-000084: Step 2 is the Purchase reversal/void (Prompt Code 8020, Transaction Type 8) of the step 1 Purchase/Capture (Prompt Code 0020) on the same terminal and repeats its Sequence Number, as Element 86 requires for a purchase reversal/void (ATL105 2026-3, PDF p.402). No other test data fi | copilot |
| 37 | `f75514f7` | **REJECTED** | TC-000186 | D-10 (X_SEQ_DUPLICATE) | Standard Message Data Segment -> SequenceNumber | `` | the Sequence Number of the step 1 original, as sent | ELEM-A-RULE-101 | high | Same as TC-000084: Step 2 is the Purchase reversal/void (Prompt Code 8020, Transaction Type 8) of the step 1 Purchase/Capture (Prompt Code 0020) on the same terminal and repeats its Sequence Number, as Element 86 requires for a purchase reversal/void (ATL105 2026-3, PDF p.402). No other test data fi | copilot |
| 38 | `50ba864b` | **REJECTED** | TC-000231 | D-10 (X_SEQ_DUPLICATE) | Standard Message Data Segment -> SequenceNumber | `` | the Sequence Number of the step 1 original, as sent | ELEM-A-RULE-101 | high | Same as TC-000084: Step 2 is the Purchase reversal/void (Prompt Code 8020, Transaction Type 8) of the step 1 Purchase/Capture (Prompt Code 0020) on the same terminal and repeats its Sequence Number, as Element 86 requires for a purchase reversal/void (ATL105 2026-3, PDF p.402). No other test data fi | copilot |
| 39 | `11584d23` | **REJECTED** | TC-000281 | D-10 (X_SEQ_DUPLICATE) | Standard Message Data Segment -> SequenceNumber | `` | the Sequence Number of the step 1 original, as sent | ELEM-A-RULE-101 | high | Same as TC-000084: Step 2 is the Purchase reversal/void (Prompt Code 8020, Transaction Type 8) of the step 1 Purchase/Capture (Prompt Code 0020) on the same terminal and repeats its Sequence Number, as Element 86 requires for a purchase reversal/void (ATL105 2026-3, PDF p.402). No other test data fi | copilot |
| 40 | `17ab9c68` | **REJECTED** | TC-000329 | D-10 (X_SEQ_DUPLICATE) | Standard Message Data Segment -> SequenceNumber | `` | the Sequence Number of the step 1 original, as sent | ELEM-A-RULE-101 | high | Same as TC-000084: Step 2 is the Purchase reversal/void (Prompt Code 8020, Transaction Type 8) of the step 1 Purchase/Capture (Prompt Code 0020) on the same terminal and repeats its Sequence Number, as Element 86 requires for a purchase reversal/void (ATL105 2026-3, PDF p.402). No other test data fi | copilot |
| 41 | `c194ca05` | **REJECTED** | TC-000374 | D-10 (X_SEQ_DUPLICATE) | Standard Message Data Segment -> SequenceNumber | `` | the Sequence Number of the step 1 original, as sent | ELEM-A-RULE-101 | high | Same as TC-000084: Step 2 is the Purchase reversal/void (Prompt Code 8020, Transaction Type 8) of the step 1 Purchase/Capture (Prompt Code 0020) on the same terminal and repeats its Sequence Number, as Element 86 requires for a purchase reversal/void (ATL105 2026-3, PDF p.402). No other test data fi | copilot |
| 42 | `9e92a759` | **REJECTED** | TC-000084 | D-02 (FIELD_5) | Standard Message Data Segment -> ApprovalNumber | `` | the Approval Number of the step 1 response (runtime_link stand-in, replaced at run time) | ELEM-A-RULE-025 | high | Step 2 is the Purchase reversal/void (Transaction Type 8) of step 1, not a new purchase. Element 5 requires the Approval Number on reversals for matching to the original purchase (ATL105 2026-3, PDF p.361); the file sends a 6-character stand-in that its test_data_meta sidecar declares as the step 1  | copilot |
| 43 | `6547bbf3` | **REJECTED** | TC-000141 | D-02 (FIELD_5) | Standard Message Data Segment -> ApprovalNumber | `` | the Approval Number of the step 1 response (runtime_link stand-in, replaced at run time) | ELEM-A-RULE-025 | high | Same as TC-000084: Step 2 is the Purchase reversal/void (Transaction Type 8) of step 1, not a new purchase. Element 5 requires the Approval Number on reversals for matching to the original purchase (ATL105 2026-3, PDF p.361); the file sends a 6-character stand-in that its test_data_meta sidecar decl | copilot |
| 44 | `45fabf29` | **REJECTED** | TC-000186 | D-02 (FIELD_5) | Standard Message Data Segment -> ApprovalNumber | `` | the Approval Number of the step 1 response (runtime_link stand-in, replaced at run time) | ELEM-A-RULE-025 | high | Same as TC-000084: Step 2 is the Purchase reversal/void (Transaction Type 8) of step 1, not a new purchase. Element 5 requires the Approval Number on reversals for matching to the original purchase (ATL105 2026-3, PDF p.361); the file sends a 6-character stand-in that its test_data_meta sidecar decl | copilot |
| 45 | `b18b3593` | **REJECTED** | TC-000231 | D-02 (FIELD_5) | Standard Message Data Segment -> ApprovalNumber | `` | the Approval Number of the step 1 response (runtime_link stand-in, replaced at run time) | ELEM-A-RULE-025 | high | Same as TC-000084: Step 2 is the Purchase reversal/void (Transaction Type 8) of step 1, not a new purchase. Element 5 requires the Approval Number on reversals for matching to the original purchase (ATL105 2026-3, PDF p.361); the file sends a 6-character stand-in that its test_data_meta sidecar decl | copilot |
| 46 | `2bbae55e` | **REJECTED** | TC-000281 | D-02 (FIELD_5) | Standard Message Data Segment -> ApprovalNumber | `` | the Approval Number of the step 1 response (runtime_link stand-in, replaced at run time) | ELEM-A-RULE-025 | high | Same as TC-000084: Step 2 is the Purchase reversal/void (Transaction Type 8) of step 1, not a new purchase. Element 5 requires the Approval Number on reversals for matching to the original purchase (ATL105 2026-3, PDF p.361); the file sends a 6-character stand-in that its test_data_meta sidecar decl | copilot |
| 47 | `11fa82b4` | **REJECTED** | TC-000329 | D-02 (FIELD_5) | Standard Message Data Segment -> ApprovalNumber | `` | the Approval Number of the step 1 response (runtime_link stand-in, replaced at run time) | ELEM-A-RULE-025 | high | Same as TC-000084: Step 2 is the Purchase reversal/void (Transaction Type 8) of step 1, not a new purchase. Element 5 requires the Approval Number on reversals for matching to the original purchase (ATL105 2026-3, PDF p.361); the file sends a 6-character stand-in that its test_data_meta sidecar decl | copilot |
| 48 | `09536a6e` | **REJECTED** | TC-000374 | D-02 (FIELD_5) | Standard Message Data Segment -> ApprovalNumber | `` | the Approval Number of the step 1 response (runtime_link stand-in, replaced at run time) | ELEM-A-RULE-025 | high | Same as TC-000084: Step 2 is the Purchase reversal/void (Transaction Type 8) of step 1, not a new purchase. Element 5 requires the Approval Number on reversals for matching to the original purchase (ATL105 2026-3, PDF p.361); the file sends a 6-character stand-in that its test_data_meta sidecar decl | copilot |
| 49 | `8824c218` | **REJECTED** | TC-000084 | D-11 (SEG130_MISSING) | Segment 130 (EMV Request Data Segment) | `` |  | SEG-RULE-115 | high | Step 2 is a plain Financial Transaction Request: the Purchase reversal/void (Transaction Type 8) of the contactless chip purchase of step 1. Segment 130 belongs to the EMV Financial Transaction Request, and Section 10.14.2.4 states that EMV data is not required on Reversal transactions (ATL105 2026- | copilot |
| 50 | `5cd8a96f` | **REJECTED** | TC-000084 | D-13 (FIELD_12) | Standard Message Data Segment -> CardDiscretionaryBlockData | `` | the original's expiry as YYMM (truncated Track 2), as sent | - | high | Step 2 is the Purchase reversal/void (Transaction Type 8) of the card-read purchase of step 1, not a new card read. A void passes only the account number and the expiration date (Appendix J note 1) and follow-up transactions use truncated Track 2 (Section 10.1.1.2, ATL105 2026-3, PDF p.79), so Card  | copilot |
| 51 | `acee6c7e` | **REJECTED** | TC-000141 | D-13 (FIELD_12) | Standard Message Data Segment -> CardDiscretionaryBlockData | `` | the original's expiry as YYMM (truncated Track 2), as sent | - | high | Same as TC-000084: Step 2 is the Purchase reversal/void (Transaction Type 8) of the card-read purchase of step 1, not a new card read. A void passes only the account number and the expiration date (Appendix J note 1) and follow-up transactions use truncated Track 2 (Section 10.1.1.2, ATL105 2026-3,  | copilot |
| 52 | `5c663cbf` | **REJECTED** | TC-000186 | D-13 (FIELD_12) | Standard Message Data Segment -> CardDiscretionaryBlockData | `` | the original's expiry as YYMM (truncated Track 2), as sent | - | high | Same as TC-000084: Step 2 is the Purchase reversal/void (Transaction Type 8) of the card-read purchase of step 1, not a new card read. A void passes only the account number and the expiration date (Appendix J note 1) and follow-up transactions use truncated Track 2 (Section 10.1.1.2, ATL105 2026-3,  | copilot |
| 53 | `18eee06d` | **REJECTED** | TC-000374 | D-13 (FIELD_12) | Standard Message Data Segment -> CardDiscretionaryBlockData | `` | the original's expiry as YYMM (truncated Track 2), as sent | - | high | Same as TC-000084: Step 2 is the Purchase reversal/void (Transaction Type 8) of the card-read purchase of step 1, not a new card read. A void passes only the account number and the expiration date (Appendix J note 1) and follow-up transactions use truncated Track 2 (Section 10.1.1.2, ATL105 2026-3,  | copilot |
| 54 | `bc64cc6e` | **REJECTED** | TC-000141 | D-11 (TABLE_005) | Variable Information Data Segment -> Table 005 (Point-of-Service Entry Mode) | `` | 021 - entry mode 02 on the void of an entry mode 90 original, as sent | - | high | Step 2 is the Purchase reversal/void (Transaction Type 8) of the swiped purchase of step 1, which sent entry mode 90 (Table 005 = 901). Appendix J note 1 makes such a void use entry mode 02, which step 2 sends (021). The validator did not know the leg role void and took the step for a new purchase - | copilot |
| 55 | `7d0ad838` | **NEW_DEFECT** | TC-000231 | D-16 | Standard Message Data Segment -> CardDiscretionaryBlockData | `0530 - the keyed original's expiry as MMYY (May 2030)` | 3005 - the expiry as YYMM | - | high | Step 2 is the Purchase reversal/void (Transaction Type 8) of the keyed purchase of step 1 (Table 005 = 011, entry mode 01 Manual/keyed, expiry MMYY 0530) and repeats 0530, which read as YYMM is month 30. A follow-on transaction sends the stored card data as Account Number = YYMM (Section 10.1.8.2).  | copilot |
| 56 | `9c98eee2` | **NEW_DEFECT** | TC-000281 | D-16 | Standard Message Data Segment -> CardDiscretionaryBlockData | `0929 - the original's expiry as MMYY (September 2029)` | 2909 - the expiry as YYMM | - | high | Step 2 is the Purchase reversal/void (Transaction Type 8) of the purchase of step 1, keyed after a chip fallback (Table 005 = 791, entry mode 79 Contact and Contactless chip fallback to manual, expiry MMYY 0929), and repeats 0929, which read as YYMM is month 29. A follow-on transaction sends the sto | copilot |
| 57 | `61cd0bc1` | **NEW_DEFECT** | TC-000329 | D-16 | Standard Message Data Segment -> CardDiscretionaryBlockData | `0727 - the original's expiry as MMYY (July 2027)` | 2707 - the expiry as YYMM | - | medium | Step 2 is the Purchase reversal/void (Transaction Type 8) of the credential-on-file purchase of step 1 (Table 005 = 101, entry mode 10, expiry 0727 as MMYY) and repeats 0727, which read as YYMM is month 27. Medium confidence: the expiry format of a stored credential is an open point for BUYPASS (S-0 | copilot |

Quoted compendium text (word for word, with the source it was verified in):

- **compendium p.247** [result 1]: "Table Length N3 Fixed length 004 Terminal Transaction Number N4"
- **ELEM-B-RULE-140** (compendium p.215; spec p13-159) [result 2]: "Non-Fuel products in DS 102 (especially MasterCard Enhanced Fleet EMV)"
- **VARINFO-RULE-188** (compendium p.262; spec pI-81) [result 3]: "every product code in 078 also present in Product Code Data Segment 102"
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [result 4]: "Reserved; not interpreted as Online Refund/Refund Authorization Indicator"
- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [result 5]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original"
- **VARINFO-RULE-197** (compendium p.263; spec pI-88) [result 6]: "Table 082 optional (highly encouraged with Table 063); absence not an error"
- **ADDINFO-RULE-046** (compendium p.264; spec pK-26) [result 7]: "I-049/18 = 0/1 or absent"
- **ADDINFO-RULE-051** (compendium p.264; spec pK-31) [result 8]: "MasterCard/Maestro + I-049/22 = Y"
- **ADDINFO-RULE-058** (compendium p.265; spec pK-30–pK-31) [result 9]: "Table 039 returned only when request had I-049/26"
- **ADDINFO-RULE-061** (compendium p.265; spec pK-33) [result 10]: "returned only if I-049/27 = Y"
- **ADDINFO-RULE-057** (compendium p.264; spec pK-30, pI-78–pI-79) [result 11]: "merchant retains TLID and sends it in I-072 on subsequent MasterCard/Maestro txns"
- **VARINFO-RULE-184** (compendium p.262; spec pI-78–pI-79) [result 12]: "Table 072 carries the retained TLID"
- **ELEM-A-RULE-069** (compendium p.81; spec p13-51/52) [result 14]: "followed by No. 63 + mandatory segment (100/105/108/109/116)"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 16]: "Local totals: Purchase +count/+amount"
- **SEG-RULE-115** (compendium p.41; spec p12-53) [result 17]: "EMV Financial Transaction Request -> Seg 130 in Data Section 3"
- **ELEM-A-RULE-025** (compendium p.79; spec p13-28) [result 18]: "required on reversals"
- **ELEM-A-RULE-101** (compendium p.82; spec p13-69) [result 19]: "Sequence Number equals original transaction's"
- **ELEM-A-RULE-063** (compendium p.80; spec p13-46) [result 21]: "? download, 0 single-message, 1 multimessage"
- **ELEM-A-RULE-036** (compendium p.80; spec p13-32) [result 27]: "expiration date MMYY in No. 12"
- **CODE-RULE-053** (compendium p.292; spec p9-8) [result 28]: "non-gift card cancellations subtract from AO"
- **compendium p.61** [result 29]: "N, 8 bytes fixed, two assumed decimals"
- **ELEM-A-RULE-025** (compendium p.79; spec p13-28) [result 32]: "required on reversals"
- **SEG-RULE-013** (compendium p.38; spec p12-7) [result 33]: "Encrypted PIN Block Data (F8, Elem 33, max 36) = 16-20 byte KSN + 16-byte PIN block"
- **SEG-RULE-108** (compendium p.41; spec p12-50) [result 34]: "Transaction with MasterCard Token, DSRP, or Visa TAVV data -> Seg 123 required"
- **ELEM-A-RULE-101** (compendium p.82; spec p13-69) [result 35]: "Sequence Number equals original transaction's"
- **ELEM-A-RULE-101** (compendium p.82; spec p13-69) [result 36]: "Sequence Number equals original transaction's"
- **ELEM-A-RULE-101** (compendium p.82; spec p13-69) [result 37]: "Sequence Number equals original transaction's"
- **ELEM-A-RULE-101** (compendium p.82; spec p13-69) [result 38]: "Sequence Number equals original transaction's"
- **ELEM-A-RULE-101** (compendium p.82; spec p13-69) [result 39]: "Sequence Number equals original transaction's"
- **ELEM-A-RULE-101** (compendium p.82; spec p13-69) [result 40]: "Sequence Number equals original transaction's"
- **ELEM-A-RULE-101** (compendium p.82; spec p13-69) [result 41]: "Sequence Number equals original transaction's"
- **ELEM-A-RULE-025** (compendium p.79; spec p13-28) [result 42]: "required on reversals"
- **ELEM-A-RULE-025** (compendium p.79; spec p13-28) [result 43]: "required on reversals"
- **ELEM-A-RULE-025** (compendium p.79; spec p13-28) [result 44]: "required on reversals"
- **ELEM-A-RULE-025** (compendium p.79; spec p13-28) [result 45]: "required on reversals"
- **ELEM-A-RULE-025** (compendium p.79; spec p13-28) [result 46]: "required on reversals"
- **ELEM-A-RULE-025** (compendium p.79; spec p13-28) [result 47]: "required on reversals"
- **ELEM-A-RULE-025** (compendium p.79; spec p13-28) [result 48]: "required on reversals"
- **SEG-RULE-115** (compendium p.41; spec p12-53) [result 49]: "EMV Financial Transaction Request -> Seg 130 in Data Section 3"
- **ATL105 2026-3, PDF p.631** [result 50]: "previously authorized credit and debit transactions (Voids and Completions) can only pass the account number and expiration date to BUYPASS"
- **ATL105 2026-3, PDF p.631** [result 51]: "previously authorized credit and debit transactions (Voids and Completions) can only pass the account number and expiration date to BUYPASS"
- **ATL105 2026-3, PDF p.631** [result 52]: "previously authorized credit and debit transactions (Voids and Completions) can only pass the account number and expiration date to BUYPASS"
- **ATL105 2026-3, PDF p.631** [result 53]: "previously authorized credit and debit transactions (Voids and Completions) can only pass the account number and expiration date to BUYPASS"
- **ATL105 2026-3, PDF p.631** [result 54]: "They will use a PAN Entry Mode code 02 when referencing an original Purchase or Authorization transaction in which a PAN Entry Mode code 90 was used"
- **ATL105 2026-3, PDF p.92** [result 55]: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date"
- **ATL105 2026-3, PDF p.92** [result 56]: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date"
- **ATL105 2026-3, PDF p.92** [result 57]: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date"
<!-- ATL105-KB:AI-REVIEW:END -->

<a id="appendix"></a>

## Appendix - run files checked, documents and how this sheet was produced

The run's `MANIFEST.json` lists 3,114 files with their SHA-256; 3,069 of them are in the folder (not in the folder: coverage 43, reports 2 - not needed for this validation). Files these test cases use:

| File | SHA-256 | Same as MANIFEST.json |
|---|---|---|
| [test_cases/test_cases.jsonl](../run_set_24_11_mastercard/test_cases/test_cases.jsonl) | `16830090ede0c3b3…` | yes |
| [test_data/TD-TC-000219.step1.purchase.json](../run_set_24_11_mastercard/test_data/TD-TC-000219.step1.purchase.json) | `6d49799205087e6b…` | yes |
| [test_data/TD-TC-000219.step2.reversal.json](../run_set_24_11_mastercard/test_data/TD-TC-000219.step2.reversal.json) | `7d926c1aa860c38e…` | yes |
| [test_data/TD-TC-000271.step1.purchase.json](../run_set_24_11_mastercard/test_data/TD-TC-000271.step1.purchase.json) | `a725dce87e3a1049…` | yes |
| [test_data/TD-TC-000271.step2.reversal.json](../run_set_24_11_mastercard/test_data/TD-TC-000271.step2.reversal.json) | `fc59618347e244eb…` | yes |
| [test_data/TD-TC-000948.json](../run_set_24_11_mastercard/test_data/TD-TC-000948.json) | `f5f3919f2c1c7bc5…` | yes |
| [test_data/TD-TC-000949.json](../run_set_24_11_mastercard/test_data/TD-TC-000949.json) | `4a5ace512b7a81cd…` | yes |
| [test_data/TD-TC-000952.json](../run_set_24_11_mastercard/test_data/TD-TC-000952.json) | `540c54da5e866b50…` | yes |
| [test_data/TD-TC-000954.json](../run_set_24_11_mastercard/test_data/TD-TC-000954.json) | `9abbbe9f27ba108d…` | yes |
| [test_data/TD-TC-000030.step1.purchase.json](../run_set_24_11_mastercard/test_data/TD-TC-000030.step1.purchase.json) | `abb315307d24b08d…` | yes |
| [test_data/TD-TC-000030.step2.void.json](../run_set_24_11_mastercard/test_data/TD-TC-000030.step2.void.json) | `a144f8843dafe0cb…` | yes |
| [test_data/TD-TC-000437.step1.auth-only.json](../run_set_24_11_mastercard/test_data/TD-TC-000437.step1.auth-only.json) | `2fbee19bc5206d4b…` | yes |
| [test_data/TD-TC-000437.step2.completion.json](../run_set_24_11_mastercard/test_data/TD-TC-000437.step2.completion.json) | `3a27ea8a4ecba422…` | yes |
| [test_data/TD-TC-000437.step3.totals.json](../run_set_24_11_mastercard/test_data/TD-TC-000437.step3.totals.json) | `dae0a5f9883c0aeb…` | yes |
| [test_data/TD-TC-000459.step1.auth-only.json](../run_set_24_11_mastercard/test_data/TD-TC-000459.step1.auth-only.json) | `5bfdf33a8e32d8f9…` | yes |
| [test_data/TD-TC-000459.step2.completion.json](../run_set_24_11_mastercard/test_data/TD-TC-000459.step2.completion.json) | `8018cfbaab4c7dfb…` | yes |
| [test_data/TD-TC-000459.step3.totals.json](../run_set_24_11_mastercard/test_data/TD-TC-000459.step3.totals.json) | `a78b45a26b41c05f…` | yes |
| [test_data/TD-TC-000950.json](../run_set_24_11_mastercard/test_data/TD-TC-000950.json) | `a862d2fa17f3e710…` | yes |
| [test_data/TD-TC-000963.json](../run_set_24_11_mastercard/test_data/TD-TC-000963.json) | `37e97421ac63039c…` | yes |
| [test_data/TD-TC-000141.step1.purchase.json](../run_set_24_11_mastercard/test_data/TD-TC-000141.step1.purchase.json) | `b51f40993426c126…` | yes |
| [test_data/TD-TC-000141.step2.void.json](../run_set_24_11_mastercard/test_data/TD-TC-000141.step2.void.json) | `21f39e6a24884172…` | yes |
| [test_data/TD-TC-000343.json](../run_set_24_11_mastercard/test_data/TD-TC-000343.json) | `b7083ba3d4ea97b6…` | yes |
| [test_data/TD-TC-000438.step1.auth-only.json](../run_set_24_11_mastercard/test_data/TD-TC-000438.step1.auth-only.json) | `68f83f079760b905…` | yes |
| [test_data/TD-TC-000438.step2.totals.json](../run_set_24_11_mastercard/test_data/TD-TC-000438.step2.totals.json) | `b4395216f6199e75…` | yes |
| [test_data/TD-TC-000972.json](../run_set_24_11_mastercard/test_data/TD-TC-000972.json) | `2bb8ce674a9f7986…` | yes |
| [test_data/TD-TC-000973.json](../run_set_24_11_mastercard/test_data/TD-TC-000973.json) | `e8188b682ea0e48a…` | yes |
| [test_data/TD-TC-000586.step1.moto-auth-only.json](../run_set_24_11_mastercard/test_data/TD-TC-000586.step1.moto-auth-only.json) | `33df6ee092ee3517…` | yes |
| [test_data/TD-TC-000586.step2.completion.json](../run_set_24_11_mastercard/test_data/TD-TC-000586.step2.completion.json) | `eef8b826d7519933…` | yes |
| [test_data/TD-TC-000111.json](../run_set_24_11_mastercard/test_data/TD-TC-000111.json) | `03e00e1fd43c9fdf…` | yes |
| [test_data/TD-TC-000633.step1.return.json](../run_set_24_11_mastercard/test_data/TD-TC-000633.step1.return.json) | `b3064138957a2487…` | yes |
| [test_data/TD-TC-000633.step2.totals.json](../run_set_24_11_mastercard/test_data/TD-TC-000633.step2.totals.json) | `5711dfaf3f3e6959…` | yes |

The other 1,492 test data files of the run were read as well, for the checks across test cases (Sequence Number per terminal, identical requests).

| Document | What it is |
|---|---|
| [Result_MD_Folder/ATL105-TD-Validation-Summary.md](Result_MD_Folder/ATL105-TD-Validation-Summary.md) | Summary: every finding with the ATL105 section, PDF page, printed page and exact text, how to check it by hand and the fix |
| [Result_MD_Folder/TC-000219.md](Result_MD_Folder/TC-000219.md) | BR1_TS5_TC18: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-000271.md](Result_MD_Folder/TC-000271.md) | BR1_TS6_TC25: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-000948.md](Result_MD_Folder/TC-000948.md) | BR1_TS29_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-000949.md](Result_MD_Folder/TC-000949.md) | BR1_TS11_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-000952.md](Result_MD_Folder/TC-000952.md) | BR1_TS175_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-000954.md](Result_MD_Folder/TC-000954.md) | BR1_TS147_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-000030.md](Result_MD_Folder/TC-000030.md) | BR1_TS1_TC36: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-000437.md](Result_MD_Folder/TC-000437.md) | BR1_TS11_TC21: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-000459.md](Result_MD_Folder/TC-000459.md) | BR1_TS12_TC18: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-000950.md](Result_MD_Folder/TC-000950.md) | BR1_TS1_TC5: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-000963.md](Result_MD_Folder/TC-000963.md) | BR1_TS6_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-000141.md](Result_MD_Folder/TC-000141.md) | BR1_TS3_TC35: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-000343.md](Result_MD_Folder/TC-000343.md) | BR1_TS7_TC44: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-000438.md](Result_MD_Folder/TC-000438.md) | BR1_TS11_TC22: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-000972.md](Result_MD_Folder/TC-000972.md) | BR1_TS3_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-000973.md](Result_MD_Folder/TC-000973.md) | BR1_TS29_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-000586.md](Result_MD_Folder/TC-000586.md) | BR1_TS19_TC4: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-000111.md](Result_MD_Folder/TC-000111.md) | BR1_TS3_TC5: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-000633.md](Result_MD_Folder/TC-000633.md) | BR1_TS21_TC8: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Manual Validation/TC-000219-Manual-Validation.md](Manual%20Validation/TC-000219-Manual-Validation.md) | BR1_TS5_TC18: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-000271-Manual-Validation.md](Manual%20Validation/TC-000271-Manual-Validation.md) | BR1_TS6_TC25: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-000949-Manual-Validation.md](Manual%20Validation/TC-000949-Manual-Validation.md) | BR1_TS11_TC1: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-000952-Manual-Validation.md](Manual%20Validation/TC-000952-Manual-Validation.md) | BR1_TS175_TC1: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-000954-Manual-Validation.md](Manual%20Validation/TC-000954-Manual-Validation.md) | BR1_TS147_TC2: step-by-step manual validation guide with the ATL105 extracts |

Produced with (from `core-auth-ai-validation-framework/regression-artifact-validator`): `python knowledge_base/atl105_kb.py validate-run --run core-auth-ai-validation-framework/regression-artifact-validator/run_set_24_11_mastercard`. The validator ran on all 973 test cases of the run; this sheet covers the test cases above.

