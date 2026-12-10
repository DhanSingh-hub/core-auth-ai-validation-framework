# American Express Credit run 65BR-27-11: defect demo sheet for the BA review

> <!-- ATL105-KB:EASY-READ --> **Easier to read:** [American_Express_Credit_Defect_Sheet_Easy_Read.md](American_Express_Credit_Defect_Sheet_Easy_Read.md) lists only the defects, each with one example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 2026-3 PDF page to check it by hand. This sheet keeps the full technical detail.

## Purpose and scope

This sheet validates the AI-generated run `american_express_credit` (main run, 811 test cases) with the ATL105 validator and the ATL105 v2026-5 knowledge base. It shows what changed since the previous recorded run, every defect the validator finds with all affected test cases, and the actual and expected test data of representative test cases. Every finding was produced by the ATL105 validator from the test case definitions and their test data files, every ATL105 text quoted here was found word for word on its PDF page, and every compendium rule cited was checked against the knowledge base.

| Item | Value |
|---|---|
| Run | [american_express_credit](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/) - MasterCard Credit run of 27 Nov 2026, build `atl105-full-generated-90d9c61eb6` (only this run was used; its files were checked against the run's own MANIFEST.json - see the appendix) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf` |
| Test cases | [TC-011628](#tc-011628), [TC-011868](#tc-011868), [TC-012458](#tc-012458), [TC-012459](#tc-012459), [TC-011983](#tc-011983), [TC-012006](#tc-012006), [TC-011613](#tc-011613), [TC-011647](#tc-011647), [TC-011854](#tc-011854), [TC-012450](#tc-012450), [TC-012136](#tc-012136), [TC-011636](#tc-011636), [TC-011873](#tc-011873), [TC-012181](#tc-012181) |
| AI result | FAIL 13 · REVIEW 1 |
| Readiness | 8 `needs_client_input`, 5 `requires_review`, 1 `ready` |

- **TC** = test case: what the test says it will exercise (`test_cases.jsonl`, one test case per line).
- **TD** = test data: the request prepared for transmission to the host (`test_data/TD-TC-....json`).
- **DS** = data segment (Segment 100, 111, ...); **on the wire** = actually included in the transmitted request.
- **Element** = ATL105 data element (Chapter 13); **Table** = Variable Information table in Segment 111 (Appendix I).
- **FAIL** = must be fixed; **BLOCKED** = cannot run until a client or run-time value is supplied; **REVIEW** = to correct or to confirm with BUYPASS.

These are composition defects in the delivered test cases and test data, found by reading them against ATL105 - not observed production failures. No host transactions were executed for this review.

## What changed since the 27-11 run

The same validator (same ATL105 rules) was run on the 27-11 run (`mastercard_Credit_27_11_24`, 839 test cases, 1,440 test data files: FAIL 34 · BLOCKED 804 · REVIEW 1) and on this run (811 test cases, 1,404 test data files: FAIL 810 · REVIEW 1), so the counts below can be compared. Both runs are recorded in the ATL105 knowledge base (run keys `mastercard_Credit_27_11_24:main:20261127-171107-62a3bc` and `american_express_credit:main:20261130-165657-f86893`). A regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.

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

| Id | Defect | Kind | 27-11 (839 TCs) | this run (811 TCs) | Change |
|---|---|---|---:|---:|---|
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | Test data defect | 28 | 28 | same |
| D-09 | A negative test breaks more than the one rule it is meant to break | Test data defect | 3 | 270 | more |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | Test data defect | 11 | 538 | more |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | Test data defect | 4 | 5 | more |
| C-03 | Test case marked 'ready' although its Terminal Identifier is a placeholder | Test case issue to correct | 0 | 1 | **new** |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | Test case issue to correct | 299 | 291 | fewer |
| Q-02 | Quote is on a different page than cited | Citation issue | 1 | 0 | **fixed** |
| Q-03 | Quote is not word-for-word | Citation issue | 44 | 37 | fewer |
| Q-04 | Citation or device checkpoint from an unrelated section or document | Citation issue | 51 | 51 | same |
| I-01 | Terminal Identifier is a generated placeholder | Awaiting client input / run-time value | 838 | 809 | fewer |
| I-04 | EMV chip data is generated, not from a card / simulator | Awaiting client input / run-time value | 243 | 241 | fewer |
| I-05 | Totals Request device versions are generated placeholders | Awaiting client input / run-time value | 74 | 74 | same |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | Awaiting client input / run-time value | 102 | 101 | fewer |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | To confirm with BUYPASS / SME | 49 | 51 | more |
| C-08 | Same request as another test case (difference only on the device / response side) | To confirm with BUYPASS / SME | 0 | 1 | **new** |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | To confirm with BUYPASS / SME | 95 | 97 | more |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | To confirm with BUYPASS / SME | 10 | 10 | same |
| S-05 | Other points to confirm | To confirm with BUYPASS / SME | 86 | 86 | same |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | To confirm with BUYPASS / SME | 8 | 8 | same |

New in this run: **C-08**, **C-03**. Gone: Q-02.

### Declared stand-in values

This run declares its run-time links and client values in `test_data_meta/<file>.meta.json` (`valueSubstitutions`), as its DELIVERY_CONTRACT.md describes: the test data carries a format-valid stand-in and the sidecar names what replaces it. 212 findings of checks that only compare the declared stand-in with the test case's placeholder (or with the original step) are reported as I-11 (run-time link) or I-12 (client value) - awaiting values, not defects (decision recorded in the knowledge base); each keeps the validator's own text. 104 findings on declared fields are kept as they are, because their check (format, presence, structure or test design) does not depend on the substituted value. The AI review checks one example of each kind ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part E).

| Validator finding | Rule | Declared as | Reported as | Findings |
|---|---|---|---|---:|
| D-09 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 191 |
| D-06 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 21 |
| D-09 | `FIELD_2` | awaiting_client_value | D-09 (kept) | 97 |
| D-11 | `FIELD_2` | awaiting_client_value | D-11 (kept) | 7 |

## Defects in this sheet

**In the run** = test cases of the whole run (811) with the defect; **shown** = test cases of this sheet. Each defect section lists every affected test case of the run.

| Defect | In the run | Shown | Kind | Defect id | Priority |
|---|---:|---:|---|---|---|
| [1. Other negative tests that break a second rule besides the one under test](#d1) | 270 | 5 | Test data defect | D-09 (also in 27-11 (3 test cases)) | High |
| [2. Card read from the chip or stripe, but the card data is only an MMYY expiry](#d2) | 5 | 2 | Test data defect | D-13 (also in 27-11 (4 test cases)) | High |
| [3. Totals Request does not match the transactions of the flow](#d3) | 28 | 2 | Test data defect | D-01 (also in 27-11 (28 test cases)) | High |
| [4. The Terminal Identifier is a generated placeholder, yet the test cases are marked ready](#d4) | 809 | 13 | Awaiting client input / run-time value | I-01 (also in 27-11 (838 test cases)) | High |
| [5. Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)](#d5) | 538 | 8 | Test data defect | D-11 (also in 27-11 (11 test cases)) | High |
| [6. 'Different terminal' negative tests use a terminal BUYPASS does not know](#d6) | 51 | 1 | To confirm with BUYPASS / SME | C-07 (also in 27-11 (49 test cases)) | Medium |
| [7. Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed](#d7) | 10 | 1 | To confirm with BUYPASS / SME | S-05 (also in 27-11 (10 test cases)) | Medium |
| [8. EMV chip data is generated, not captured from a card or simulator](#d8) | 241 | 9 | Awaiting client input / run-time value | I-04 (also in 27-11 (243 test cases)) | Medium |
| [9. Expiry format for stored credentials (entry mode 10) not stated](#d9) | 97 | 3 | To confirm with BUYPASS / SME | S-01 (also in 27-11 (95 test cases)) | Medium |
| [10. Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)](#d10) | 101 | 2 | Awaiting client input / run-time value | I-12 (also in 27-11 (102 test cases)) | Medium |
| [11. Other points to confirm](#d11) | 76 | 2 | To confirm with BUYPASS / SME | S-05 (also in 27-11 (76 test cases)) | Medium |
| [12. Totals Request device versions are generated placeholders](#d12) | 74 | 4 | Awaiting client input / run-time value | I-05 (also in 27-11 (74 test cases)) | Medium |
| [13. Totals: Authorization Only (AO) bucket after the flow](#d13) | 10 | 2 | To confirm with BUYPASS / SME | S-02 (also in 27-11 (10 test cases)) | Medium |
| [14. Expected Response Code not stated for a step, or several codes accepted](#d14) | 291 | 2 | Test case issue to correct | C-04 (also in 27-11 (299 test cases)) | Medium |
| [15. Same request as another test case (difference only on the device / response side)](#d15) | 1 | 1 | To confirm with BUYPASS / SME | C-08 (new in this run (0 test cases in 27-11)) | Medium |
| [16. Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts](#d16) | 8 | 1 | To confirm with BUYPASS / SME | S-06 (also in 27-11 (8 test cases)) | Medium |
| [17. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#d17) | 88 | 4 | Citation issue | Q-03 (also in 27-11 (95 test cases)) | Low |

<a id="d1"></a>

## Defect 1: Other negative tests that break a second rule besides the one under test

**Priority:** High · **Kind:** Test data defect · **Test cases:** 5 shown (270 in the run) · **Defect id:** D-09 (also in 27-11 (3 test cases))

<details><summary>All 270 test cases of the run with this defect (click to expand)</summary>

[TC-011628](#tc-011628), [TC-011629](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L17), [TC-011630](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L18), [TC-011631](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L19), [TC-011640](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L28), [TC-011641](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L29), [TC-011654](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L42), [TC-011671](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L59), [TC-011672](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L60), [TC-011673](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L61), [TC-011674](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L62), [TC-011684](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L72), [TC-011685](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L73), [TC-011696](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L84), [TC-011713](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L96), [TC-011714](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L97), [TC-011715](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L98), [TC-011716](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L99), [TC-011725](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L107), [TC-011726](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L108), [TC-011736](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L118), [TC-011752](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L129), [TC-011753](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L130), [TC-011754](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L131), [TC-011755](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L132), [TC-011764](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L140), [TC-011765](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L141), [TC-011775](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L151), [TC-011790](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L161), [TC-011791](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L162), [TC-011792](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L163), [TC-011793](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L164), [TC-011802](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L171), [TC-011803](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L172), [TC-011813](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L182), [TC-011829](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L193), [TC-011830](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L194), [TC-011831](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L195), [TC-011832](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L196), [TC-011841](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L203), [TC-011842](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L204), [TC-011852](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L214), [TC-011868](#tc-011868), [TC-011869](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L226), [TC-011870](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L227), [TC-011871](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L228), [TC-011881](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L238), [TC-011882](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L239), [TC-011892](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L248), [TC-011911](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L261), [TC-011912](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L262), [TC-011913](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L263), [TC-011914](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L264), [TC-011923](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L271), [TC-011924](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L272), [TC-011934](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L282), [TC-011937](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L285), [TC-011938](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L286), [TC-011939](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L287), [TC-011940](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L288), [TC-011944](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L292), [TC-011945](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L293), [TC-011949](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L297), [TC-011951](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L299), [TC-011952](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L300), [TC-011953](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L301), [TC-011954](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L302), [TC-011958](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L306), [TC-011959](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L307), [TC-011963](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L311), [TC-011966](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L314), [TC-011967](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L315), [TC-011968](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L316), [TC-011969](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L317), [TC-011980](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L328), [TC-011986](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L334), [TC-011987](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L335), [TC-011989](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L337), [TC-011990](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L338), [TC-011991](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L339), [TC-011992](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L340), [TC-012003](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L351), [TC-012009](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L357), [TC-012010](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L358), [TC-012014](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L362), [TC-012015](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L363), [TC-012016](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L364), [TC-012017](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L365), [TC-012026](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L374), [TC-012031](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L379), [TC-012032](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L380), [TC-012034](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L382), [TC-012035](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L383), [TC-012036](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L384), [TC-012037](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L385), [TC-012046](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L394), [TC-012051](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L399), [TC-012052](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L400), [TC-012054](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L402), [TC-012055](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L403), [TC-012056](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L404), [TC-012057](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L405), [TC-012066](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L414), [TC-012071](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L419), [TC-012072](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L420), [TC-012074](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L422), [TC-012075](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L423), [TC-012076](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L424), [TC-012077](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L425), [TC-012086](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L434), [TC-012091](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L439), [TC-012092](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L440), [TC-012094](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L442), [TC-012095](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L443), [TC-012096](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L444), [TC-012097](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L445), [TC-012106](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L454), [TC-012111](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L459), [TC-012112](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L460), [TC-012114](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L462), [TC-012115](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L463), [TC-012116](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L464), [TC-012117](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L465), [TC-012126](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L474), [TC-012131](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L479), [TC-012132](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L480), [TC-012134](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L482), [TC-012135](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L483), [TC-012136](#tc-012136), [TC-012137](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L485), [TC-012140](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L488), [TC-012145](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L493), [TC-012146](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L494), [TC-012154](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L502), [TC-012155](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L503), [TC-012156](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L504), [TC-012157](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L505), [TC-012158](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L506), [TC-012159](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L507), [TC-012161](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L509), [TC-012162](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L510), [TC-012163](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L511), [TC-012164](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L512), [TC-012167](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L515), [TC-012172](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L520), [TC-012173](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L521), [TC-012176](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L524), [TC-012177](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L525), [TC-012179](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L527), [TC-012183](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L531), [TC-012185](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L533), [TC-012186](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L534), [TC-012188](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L536), [TC-012192](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L540), [TC-012194](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L542), [TC-012195](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L543), [TC-012197](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L545), [TC-012200](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L548), [TC-012203](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L551), [TC-012204](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L552), [TC-012206](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L554), [TC-012209](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L557), [TC-012211](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L559), [TC-012212](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L560), [TC-012214](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L562), [TC-012217](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L565), [TC-012219](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L567), [TC-012220](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L568), [TC-012222](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L570), [TC-012225](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L573), [TC-012227](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L575), [TC-012228](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L576), [TC-012230](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L578), [TC-012233](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L581), [TC-012235](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L583), [TC-012236](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L584), [TC-012238](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L586), [TC-012241](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L589), [TC-012245](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L593), [TC-012249](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L597), [TC-012252](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L600), [TC-012255](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L603), [TC-012258](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L606), [TC-012261](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L609), [TC-012264](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L612), [TC-012267](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L615), [TC-012269](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L617), [TC-012271](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L619), [TC-012273](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L621), [TC-012275](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L623), [TC-012277](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L625), [TC-012279](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L627), [TC-012281](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L629), [TC-012283](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L631), [TC-012285](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L633), [TC-012287](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L635), [TC-012289](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L637), [TC-012291](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L639), [TC-012293](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L641), [TC-012295](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L643), [TC-012297](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L645), [TC-012299](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L647), [TC-012301](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L649), [TC-012303](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L651), [TC-012305](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L653), [TC-012306](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L654), [TC-012308](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L656), [TC-012309](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L657), [TC-012311](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L659), [TC-012312](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L660), [TC-012314](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L662), [TC-012315](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L663), [TC-012317](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L665), [TC-012318](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L666), [TC-012320](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L668), [TC-012322](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L670), [TC-012324](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L672), [TC-012326](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L674), [TC-012328](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L676), [TC-012330](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L678), [TC-012332](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L680), [TC-012342](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L690), [TC-012343](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L691), [TC-012345](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L693), [TC-012348](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L696), [TC-012349](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L697), [TC-012351](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L699), [TC-012354](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L702), [TC-012355](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L703), [TC-012356](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L704), [TC-012359](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L707), [TC-012360](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L708), [TC-012361](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L709), [TC-012364](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L712), [TC-012365](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L713), [TC-012366](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L714), [TC-012377](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L725), [TC-012378](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L726), [TC-012389](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L737), [TC-012390](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L738), [TC-012401](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L749), [TC-012402](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L750), [TC-012411](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L759), [TC-012412](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L760), [TC-012421](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L769), [TC-012422](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L770), [TC-012426](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L774), [TC-012427](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L775), [TC-012432](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L780), [TC-012433](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L781) and 20 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-011628](#tc-011628) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L16)) | `needs_client_input` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-011628.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011628.step1.purchase.json), [TD-TC-011628.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011628.step2.reversal.json) |
| [TC-011868](#tc-011868) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L225)) | `needs_client_input` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-011868.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011868.step1.purchase.json), [TD-TC-011868.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011868.step2.reversal.json) |
| [TC-012458](#tc-012458) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L805)) | `needs_client_input` | BUYPASS ATL105 American Express Credit SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Prompt Code omitted → declined | Required field Prompt Code omitted | [TD-TC-012458.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012458.json) |
| [TC-012459](#tc-012459) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L806)) | `needs_client_input` | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only Required field Prompt Code sent empty → declined | Required field Prompt Code sent empty | [TD-TC-012459.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012459.json) |
| [TC-012136](#tc-012136) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L484)) | `requires_review` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm) | Single rule broken: Mail/Phone Authorization Only -> Mail/Phone Purchase with Sequence Number not matching the original -> declined | [TD-TC-012136.step1.moto-auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012136.step1.moto-auth-only.json), [TD-TC-012136.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012136.step2.completion.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-011628 | 1 | [TD-TC-011628.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011628.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `349839402248133` | Account Number is not valid |
| TC-011628 | 2 | [TD-TC-011628.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011628.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `349839402248133` | Account Number is not valid |
| TC-011868 | 1 | [TD-TC-011868.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011868.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `342231529774190` | Account Number is not valid |
| TC-011868 | 1 | [TD-TC-011868.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011868.step1.purchase.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-011868 | 2 | [TD-TC-011868.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011868.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `342231529774190` | Account Number is not valid |
| TC-011868 | 2 | [TD-TC-011868.step2.reversal.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011868.step2.reversal.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-012458 | 1 | [TD-TC-012458.json line 11](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012458.json#L11) → `Standard Message Data Segment → AccountNumber` | `344702613570775` | Account Number is not valid |
| TC-012459 | 1 | [TD-TC-012459.json line 11](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012459.json#L11) → `Standard Message Data Segment → AccountNumber` | `340127095519013` | Account Number is not valid |
| TC-012136 | 1 | [TD-TC-012136.step1.moto-auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012136.step1.moto-auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `349179193582691` | Account Number is not valid |
| TC-012136 | 2 | [TD-TC-012136.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012136.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | `349179193582691` | Account Number is not valid |

### Expected behavior

- A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
- Add Table 056 sub-table 09 (MasterCard MIT/CIT category).

### Why this is a defect

- '349839402248133' has BIN 349839, which is not in the MasterCard range.
- Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category).
- Note: test_data_meta/TD-TC-012458.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). '344702613570775' has BIN 344702, which is not in the MasterCard range.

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

**Test data excerpt - [TC-011628](#tc-011628), step 1, `TD-TC-011628.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 14
"AccountNumber": "349839402248133",
// expected
"AccountNumber": "349839402248133",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
```

<a id="d2"></a>

## Defect 2: Card read from the chip or stripe, but the card data is only an MMYY expiry

**Priority:** High · **Kind:** Test data defect · **Test cases:** 2 shown (5 in the run) · **Defect id:** D-13 (also in 27-11 (4 test cases))

<details><summary>All 5 test cases of the run with this defect (click to expand)</summary>

[TC-012458](#tc-012458), [TC-012459](#tc-012459), [TC-012460](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L807), [TC-012463](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L810), [TC-012464](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L811)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-012458](#tc-012458) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L805)) | `needs_client_input` | BUYPASS ATL105 American Express Credit SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Prompt Code omitted → declined | Required field Prompt Code omitted | [TD-TC-012458.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012458.json) |
| [TC-012459](#tc-012459) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L806)) | `needs_client_input` | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only Required field Prompt Code sent empty → declined | Required field Prompt Code sent empty | [TD-TC-012459.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012459.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-012458 | 1 | [TD-TC-012458.json line 12](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012458.json#L12) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0330` | Card Discretionary Block Data is not valid |
| TC-012459 | 1 | [TD-TC-012459.json line 12](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012459.json#L12) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1029` | Card Discretionary Block Data is not valid |

### Expected behavior

- `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.

### Why this is a defect

- '0330' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.

**BA explanation:** "Table 005 says the card was read (chip or magnetic stripe), so ATL105 expects the track data after the '=' (expiry YYMM, service code, discretionary data). The request sends only a 4-digit MMYY expiry, as for a keyed card - the message contradicts itself."

### Acceptance criteria

- A read card sends its Track 2 (equivalent) data after the '=' in Card Discretionary Block Data, or the test uses a keyed entry mode when only the expiry is known.

**Specification reference (ATL105, word for word):**

- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.371 (printed 13-31): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." ([ATL105 text line 21712](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21712))
- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.371 (printed 13-31): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ([ATL105 text line 21710](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21710))

**Test data excerpt - [TC-012458](#tc-012458), step 1, `TD-TC-012458.json` (selected fields, actual then expected):**

```jsonc
// actual - line 7
"SegmentLength": "067",
// expected
"SegmentLength": "067",  // D-13/I-01: recalculate: 050 + length of the track data + length of the real Terminal Identifier
// actual - line 12
"CardDiscretionaryBlockData": "0330",
// expected
"CardDiscretionaryBlockData": "<Track 2 data after '=': 3003 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 3003 (YYMM), service code, discretionary data - from the client's test card
```

<a id="d3"></a>

## Defect 3: Totals Request does not match the transactions of the flow

**Priority:** High · **Kind:** Test data defect · **Test cases:** 2 shown (28 in the run) · **Defect id:** D-01 (also in 27-11 (28 test cases))

<details><summary>All 28 test cases of the run with this defect (click to expand)</summary>

[TC-011983](#tc-011983), [TC-011984](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L332), [TC-012006](#tc-012006), [TC-012007](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L355), [TC-012029](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L377), [TC-012030](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L378), [TC-012049](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L397), [TC-012050](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L398), [TC-012069](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L417), [TC-012070](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L418), [TC-012089](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L437), [TC-012090](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L438), [TC-012109](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L457), [TC-012110](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L458), [TC-012129](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L477), [TC-012130](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L478), [TC-012143](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L491), [TC-012144](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L492), [TC-012170](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L518), [TC-012171](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L519), [TC-012180](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L528), [TC-012189](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L537), [TC-012198](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L546), [TC-012207](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L555), [TC-012215](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L563), [TC-012223](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L571), [TC-012231](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L579), [TC-012239](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L587)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-011983](#tc-011983) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L331)) | `requires_review` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-011983.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step1.auth-only.json), [TD-TC-011983.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step2.completion.json), [TD-TC-011983.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step3.totals.json) |
| [TC-012006](#tc-012006) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L354)) | `requires_review` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-012006.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step1.auth-only.json), [TD-TC-012006.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step2.completion.json), [TD-TC-012006.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-011983 | 3 | [TD-TC-011983.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-012006 | 3 | [TD-TC-012006.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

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

**Test data excerpt - [TC-011983](#tc-011983), step 3, `TD-TC-011983.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d4"></a>

## Defect 4: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready

**Priority:** High · **Kind:** Awaiting client input / run-time value · **Test cases:** 13 shown (809 in the run) · **Defect id:** I-01 (also in 27-11 (838 test cases))

<details><summary>All 809 test cases of the run with this defect (click to expand)</summary>

[TC-011613](#tc-011613), [TC-011614](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L2), [TC-011615](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L3), [TC-011616](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L4), [TC-011617](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L5), [TC-011618](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L6), [TC-011619](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L7), [TC-011620](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L8), [TC-011621](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L9), [TC-011622](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L10), [TC-011623](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L11), [TC-011624](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L12), [TC-011625](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L13), [TC-011626](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L14), [TC-011627](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L15), [TC-011628](#tc-011628), [TC-011629](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L17), [TC-011630](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L18), [TC-011631](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L19), [TC-011632](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L20), [TC-011633](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L21), [TC-011634](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L22), [TC-011635](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L23), [TC-011636](#tc-011636), [TC-011637](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L25), [TC-011638](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L26), [TC-011639](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L27), [TC-011640](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L28), [TC-011641](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L29), [TC-011642](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L30), [TC-011643](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L31), [TC-011644](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L32), [TC-011645](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L33), [TC-011646](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L34), [TC-011647](#tc-011647), [TC-011648](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L36), [TC-011649](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L37), [TC-011650](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L38), [TC-011651](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L39), [TC-011652](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L40), [TC-011653](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L41), [TC-011654](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L42), [TC-011655](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L43), [TC-011656](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L44), [TC-011657](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L45), [TC-011658](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L46), [TC-011659](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L47), [TC-011660](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L48), [TC-011661](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L49), [TC-011662](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L50), [TC-011663](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L51), [TC-011664](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L52), [TC-011665](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L53), [TC-011666](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L54), [TC-011667](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L55), [TC-011668](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L56), [TC-011669](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L57), [TC-011670](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L58), [TC-011671](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L59), [TC-011672](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L60), [TC-011673](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L61), [TC-011674](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L62), [TC-011675](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L63), [TC-011676](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L64), [TC-011677](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L65), [TC-011678](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L66), [TC-011679](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L67), [TC-011680](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L68), [TC-011681](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L69), [TC-011682](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L70), [TC-011683](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L71), [TC-011684](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L72), [TC-011685](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L73), [TC-011686](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L74), [TC-011687](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L75), [TC-011688](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L76), [TC-011689](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L77), [TC-011690](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L78), [TC-011691](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L79), [TC-011692](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L80), [TC-011693](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L81), [TC-011694](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L82), [TC-011695](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L83), [TC-011696](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L84), [TC-011697](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L85), [TC-011698](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L86), [TC-011699](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L87), [TC-011701](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L88), [TC-011702](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L89), [TC-011703](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L90), [TC-011704](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L91), [TC-011706](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L92), [TC-011707](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L93), [TC-011708](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L94), [TC-011709](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L95), [TC-011713](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L96), [TC-011714](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L97), [TC-011715](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L98), [TC-011716](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L99), [TC-011717](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L100), [TC-011719](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L101), [TC-011720](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L102), [TC-011721](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L103), [TC-011722](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L104), [TC-011723](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L105), [TC-011724](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L106), [TC-011725](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L107), [TC-011726](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L108), [TC-011727](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L109), [TC-011728](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L110), [TC-011729](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L111), [TC-011730](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L112), [TC-011731](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L113), [TC-011732](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L114), [TC-011733](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L115), [TC-011734](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L116), [TC-011735](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L117), [TC-011736](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L118), [TC-011737](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L119), [TC-011738](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L120), [TC-011740](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L121), [TC-011741](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L122), [TC-011742](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L123), [TC-011743](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L124), [TC-011745](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L125), [TC-011746](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L126), [TC-011747](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L127), [TC-011748](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L128), [TC-011752](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L129), [TC-011753](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L130), [TC-011754](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L131), [TC-011755](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L132), [TC-011756](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L133), [TC-011758](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L134), [TC-011759](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L135), [TC-011760](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L136), [TC-011761](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L137), [TC-011762](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L138), [TC-011763](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L139), [TC-011764](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L140), [TC-011765](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L141), [TC-011766](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L142), [TC-011767](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L143), [TC-011768](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L144), [TC-011769](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L145), [TC-011770](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L146), [TC-011771](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L147), [TC-011772](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L148), [TC-011773](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L149), [TC-011774](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L150), [TC-011775](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L151), [TC-011776](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L152), [TC-011778](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L153), [TC-011779](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L154), [TC-011780](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L155), [TC-011781](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L156), [TC-011783](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L157), [TC-011784](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L158), [TC-011785](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L159), [TC-011786](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L160), [TC-011790](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L161), [TC-011791](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L162), [TC-011792](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L163), [TC-011793](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L164), [TC-011794](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L165), [TC-011796](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L166), [TC-011798](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L167), [TC-011799](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L168), [TC-011800](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L169), [TC-011801](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L170), [TC-011802](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L171), [TC-011803](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L172), [TC-011804](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L173), [TC-011805](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L174), [TC-011806](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L175), [TC-011807](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L176), [TC-011808](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L177), [TC-011809](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L178), [TC-011810](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L179), [TC-011811](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L180), [TC-011812](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L181), [TC-011813](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L182), [TC-011814](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L183), [TC-011815](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L184), [TC-011817](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L185), [TC-011818](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L186), [TC-011819](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L187), [TC-011820](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L188), [TC-011822](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L189), [TC-011823](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L190), [TC-011824](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L191), [TC-011825](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L192), [TC-011829](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L193), [TC-011830](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L194), [TC-011831](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L195), [TC-011832](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L196), [TC-011833](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L197), [TC-011835](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L198), [TC-011837](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L199), [TC-011838](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L200), [TC-011839](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L201), [TC-011840](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L202), [TC-011841](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L203), [TC-011842](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L204), [TC-011843](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L205), [TC-011844](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L206), [TC-011845](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L207), [TC-011846](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L208), [TC-011847](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L209), [TC-011848](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L210), [TC-011849](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L211), [TC-011850](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L212), [TC-011851](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L213), [TC-011852](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L214), [TC-011853](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L215), [TC-011854](#tc-011854), [TC-011856](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L217), [TC-011857](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L218), [TC-011858](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L219), [TC-011859](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L220), [TC-011861](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L221), [TC-011862](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L222), [TC-011863](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L223), [TC-011864](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L224), [TC-011868](#tc-011868), [TC-011869](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L226), [TC-011870](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L227), [TC-011871](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L228), [TC-011872](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L229), [TC-011873](#tc-011873), [TC-011874](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L231), [TC-011875](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L232), [TC-011876](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L233), [TC-011877](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L234), [TC-011878](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L235), [TC-011879](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L236), [TC-011880](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L237), [TC-011881](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L238), [TC-011882](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L239), [TC-011883](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L240), [TC-011884](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L241), [TC-011885](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L242), [TC-011886](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L243), [TC-011887](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L244), [TC-011888](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L245), [TC-011889](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L246), [TC-011890](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L247), [TC-011892](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L248), [TC-011893](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L249), [TC-011894](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L250) and 559 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-011628](#tc-011628) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L16)) | `needs_client_input` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-011628.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011628.step1.purchase.json), [TD-TC-011628.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011628.step2.reversal.json) |
| [TC-011868](#tc-011868) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L225)) | `needs_client_input` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-011868.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011868.step1.purchase.json), [TD-TC-011868.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011868.step2.reversal.json) |
| [TC-012458](#tc-012458) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L805)) | `needs_client_input` | BUYPASS ATL105 American Express Credit SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Prompt Code omitted → declined | Required field Prompt Code omitted | [TD-TC-012458.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012458.json) |
| [TC-012459](#tc-012459) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L806)) | `needs_client_input` | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only Required field Prompt Code sent empty → declined | Required field Prompt Code sent empty | [TD-TC-012459.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012459.json) |
| [TC-011983](#tc-011983) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L331)) | `requires_review` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-011983.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step1.auth-only.json), [TD-TC-011983.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step2.completion.json), [TD-TC-011983.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step3.totals.json) |
| [TC-012006](#tc-012006) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L354)) | `requires_review` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-012006.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step1.auth-only.json), [TD-TC-012006.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step2.completion.json), [TD-TC-012006.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step3.totals.json) |
| [TC-011613](#tc-011613) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-011613.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011613.json) |
| [TC-011647](#tc-011647) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L35)) | `requires_review` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-011647.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011647.step1.purchase.json), [TD-TC-011647.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011647.step2.totals.json) |
| [TC-011854](#tc-011854) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L216)) | `needs_client_input` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-011854.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011854.json) |
| [TC-012136](#tc-012136) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L484)) | `requires_review` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm) | Single rule broken: Mail/Phone Authorization Only -> Mail/Phone Purchase with Sequence Number not matching the original -> declined | [TD-TC-012136.step1.moto-auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012136.step1.moto-auth-only.json), [TD-TC-012136.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012136.step2.completion.json) |
| [TC-011636](#tc-011636) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L24)) | `needs_client_input` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved | Valid flow: Purchase/Capture -> Purchase Reversal | [TD-TC-011636.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011636.step1.purchase.json), [TD-TC-011636.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011636.step2.reversal.json) |
| [TC-011873](#tc-011873) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L230)) | `needs_client_input` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture with cvv2 = true → approved | Decision table: Purchase/Capture with cvv2 = true | [TD-TC-011873.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011873.json) |
| + 1 more: [TC-012181](#tc-012181) | | | | |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-011628 | - | [TD-TC-011628.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011628.step1.purchase.json#L9), [TD-TC-011628.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011628.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-011868 | - | [TD-TC-011868.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011868.step1.purchase.json#L9), [TD-TC-011868.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011868.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-012458 | - | [TD-TC-012458.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012458.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `KC47645707001` | The Terminal Identifier is a placeholder |
| TC-012459 | - | [TD-TC-012459.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012459.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `VZ15598162001` | The Terminal Identifier is a placeholder |
| TC-011983 | - | [TD-TC-011983.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step1.auth-only.json#L9), [TD-TC-011983.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-012006 | - | [TD-TC-012006.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step1.auth-only.json#L9), [TD-TC-012006.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-011613 | - | [TD-TC-011613.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011613.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-011647 | - | [TD-TC-011647.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011647.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-011854 | - | [TD-TC-011854.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011854.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-012136 | - | [TD-TC-012136.step1.moto-auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012136.step1.moto-auth-only.json#L9), [TD-TC-012136.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012136.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-011636 | - | [TD-TC-011636.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011636.step1.purchase.json#L9), [TD-TC-011636.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011636.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-011873 | - | [TD-TC-011873.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011873.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-012181 | - | [TD-TC-012181.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012181.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |

### Expected behavior

- Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.

### Why it matters

- The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'JX41894821001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '41' = Oregon (OR), United States.
- The test case flags the merchant as a placeholder (MERCHANT_PLACEHOLDER), so 'KC47645707001' was generated, not assigned by BUYPASS. Its State Code (positions 3-4) '47' = Tennessee (TN), United States.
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
- Appendix D. Valid State Codes, PDF p.516 (printed Appendix D-3): "Tennessee TN 47" ([ATL105 text line 28264](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L28264))
- Appendix D. Valid State Codes, PDF p.514 (printed Appendix D-1): "Hawaii HI 15" ([ATL105 text line 28203](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L28203))

**Test data excerpt - [TC-011628](#tc-011628), step 1, `TD-TC-011628.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 7
"SegmentLength": "082",
// expected
"SegmentLength": "082",  // I-01: recalculate: 069 + length of the real Terminal Identifier
// actual - line 9
"TerminalIdentifier": "JX41894821001",
// expected
"TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
```

<a id="d5"></a>

## Defect 5: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)

**Priority:** High · **Kind:** Test data defect · **Test cases:** 8 shown (538 in the run) · **Defect id:** D-11 (also in 27-11 (11 test cases))

<details><summary>All 538 test cases of the run with this defect (click to expand)</summary>

[TC-011613](#tc-011613), [TC-011614](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L2), [TC-011615](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L3), [TC-011616](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L4), [TC-011617](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L5), [TC-011618](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L6), [TC-011619](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L7), [TC-011620](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L8), [TC-011621](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L9), [TC-011622](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L10), [TC-011623](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L11), [TC-011624](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L12), [TC-011625](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L13), [TC-011626](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L14), [TC-011627](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L15), [TC-011632](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L20), [TC-011633](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L21), [TC-011634](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L22), [TC-011635](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L23), [TC-011636](#tc-011636), [TC-011637](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L25), [TC-011638](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L26), [TC-011639](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L27), [TC-011642](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L30), [TC-011643](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L31), [TC-011644](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L32), [TC-011645](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L33), [TC-011646](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L34), [TC-011647](#tc-011647), [TC-011648](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L36), [TC-011649](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L37), [TC-011650](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L38), [TC-011651](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L39), [TC-011652](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L40), [TC-011653](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L41), [TC-011655](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L43), [TC-011656](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L44), [TC-011657](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L45), [TC-011658](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L46), [TC-011659](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L47), [TC-011660](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L48), [TC-011661](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L49), [TC-011662](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L50), [TC-011663](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L51), [TC-011664](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L52), [TC-011665](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L53), [TC-011666](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L54), [TC-011667](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L55), [TC-011668](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L56), [TC-011669](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L57), [TC-011670](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L58), [TC-011675](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L63), [TC-011676](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L64), [TC-011677](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L65), [TC-011678](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L66), [TC-011679](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L67), [TC-011680](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L68), [TC-011681](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L69), [TC-011682](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L70), [TC-011683](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L71), [TC-011686](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L74), [TC-011687](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L75), [TC-011688](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L76), [TC-011689](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L77), [TC-011690](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L78), [TC-011691](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L79), [TC-011692](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L80), [TC-011693](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L81), [TC-011694](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L82), [TC-011695](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L83), [TC-011697](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L85), [TC-011698](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L86), [TC-011699](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L87), [TC-011701](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L88), [TC-011702](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L89), [TC-011703](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L90), [TC-011704](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L91), [TC-011706](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L92), [TC-011707](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L93), [TC-011708](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L94), [TC-011709](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L95), [TC-011717](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L100), [TC-011719](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L101), [TC-011720](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L102), [TC-011721](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L103), [TC-011722](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L104), [TC-011723](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L105), [TC-011724](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L106), [TC-011727](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L109), [TC-011728](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L110), [TC-011729](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L111), [TC-011730](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L112), [TC-011731](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L113), [TC-011732](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L114), [TC-011733](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L115), [TC-011734](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L116), [TC-011735](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L117), [TC-011737](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L119), [TC-011738](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L120), [TC-011740](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L121), [TC-011741](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L122), [TC-011742](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L123), [TC-011743](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L124), [TC-011745](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L125), [TC-011746](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L126), [TC-011747](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L127), [TC-011748](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L128), [TC-011756](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L133), [TC-011758](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L134), [TC-011759](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L135), [TC-011760](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L136), [TC-011761](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L137), [TC-011762](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L138), [TC-011763](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L139), [TC-011766](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L142), [TC-011767](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L143), [TC-011768](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L144), [TC-011769](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L145), [TC-011770](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L146), [TC-011771](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L147), [TC-011772](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L148), [TC-011773](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L149), [TC-011774](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L150), [TC-011776](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L152), [TC-011778](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L153), [TC-011779](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L154), [TC-011780](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L155), [TC-011781](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L156), [TC-011783](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L157), [TC-011784](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L158), [TC-011785](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L159), [TC-011786](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L160), [TC-011794](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L165), [TC-011796](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L166), [TC-011798](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L167), [TC-011799](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L168), [TC-011800](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L169), [TC-011801](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L170), [TC-011804](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L173), [TC-011805](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L174), [TC-011806](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L175), [TC-011807](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L176), [TC-011808](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L177), [TC-011809](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L178), [TC-011810](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L179), [TC-011811](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L180), [TC-011812](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L181), [TC-011814](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L183), [TC-011815](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L184), [TC-011817](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L185), [TC-011818](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L186), [TC-011819](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L187), [TC-011820](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L188), [TC-011822](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L189), [TC-011823](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L190), [TC-011824](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L191), [TC-011825](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L192), [TC-011833](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L197), [TC-011835](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L198), [TC-011837](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L199), [TC-011838](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L200), [TC-011839](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L201), [TC-011840](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L202), [TC-011843](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L205), [TC-011844](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L206), [TC-011845](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L207), [TC-011846](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L208), [TC-011847](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L209), [TC-011848](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L210), [TC-011849](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L211), [TC-011850](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L212), [TC-011851](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L213), [TC-011853](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L215), [TC-011854](#tc-011854), [TC-011856](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L217), [TC-011857](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L218), [TC-011858](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L219), [TC-011859](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L220), [TC-011861](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L221), [TC-011862](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L222), [TC-011863](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L223), [TC-011864](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L224), [TC-011872](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L229), [TC-011873](#tc-011873), [TC-011874](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L231), [TC-011875](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L232), [TC-011876](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L233), [TC-011877](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L234), [TC-011878](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L235), [TC-011879](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L236), [TC-011880](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L237), [TC-011883](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L240), [TC-011884](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L241), [TC-011885](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L242), [TC-011886](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L243), [TC-011887](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L244), [TC-011888](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L245), [TC-011889](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L246), [TC-011890](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L247), [TC-011893](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L249), [TC-011894](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L250), [TC-011895](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L251), [TC-011897](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L252), [TC-011899](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L253), [TC-011900](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L254), [TC-011901](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L255), [TC-011902](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L256), [TC-011904](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L257), [TC-011905](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L258), [TC-011906](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L259), [TC-011907](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L260), [TC-011915](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L265), [TC-011917](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L266), [TC-011919](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L267), [TC-011920](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L268), [TC-011921](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L269), [TC-011922](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L270), [TC-011925](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L273), [TC-011926](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L274), [TC-011927](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L275), [TC-011928](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L276), [TC-011929](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L277), [TC-011930](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L278), [TC-011931](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L279), [TC-011932](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L280), [TC-011933](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L281), [TC-011935](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L283), [TC-011936](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L284), [TC-011941](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L289), [TC-011942](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L290), [TC-011943](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L291), [TC-011946](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L294), [TC-011947](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L295), [TC-011948](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L296), [TC-011950](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L298), [TC-011955](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L303), [TC-011956](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L304), [TC-011957](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L305), [TC-011960](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L308), [TC-011961](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L309), [TC-011962](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L310), [TC-011964](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L312), [TC-011965](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L313), [TC-011970](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L318), [TC-011971](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L319), [TC-011972](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L320), [TC-011973](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L321), [TC-011974](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L322), [TC-011975](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L323), [TC-011976](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L324) and 288 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-011983](#tc-011983) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L331)) | `requires_review` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-011983.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step1.auth-only.json), [TD-TC-011983.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step2.completion.json), [TD-TC-011983.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step3.totals.json) |
| [TC-012006](#tc-012006) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L354)) | `requires_review` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-012006.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step1.auth-only.json), [TD-TC-012006.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step2.completion.json), [TD-TC-012006.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step3.totals.json) |
| [TC-011613](#tc-011613) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-011613.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011613.json) |
| [TC-011647](#tc-011647) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L35)) | `requires_review` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-011647.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011647.step1.purchase.json), [TD-TC-011647.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011647.step2.totals.json) |
| [TC-011854](#tc-011854) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L216)) | `needs_client_input` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-011854.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011854.json) |
| [TC-011636](#tc-011636) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L24)) | `needs_client_input` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved | Valid flow: Purchase/Capture -> Purchase Reversal | [TD-TC-011636.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011636.step1.purchase.json), [TD-TC-011636.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011636.step2.reversal.json) |
| [TC-011873](#tc-011873) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L230)) | `needs_client_input` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture with cvv2 = true → approved | Decision table: Purchase/Capture with cvv2 = true | [TD-TC-011873.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011873.json) |
| [TC-012181](#tc-012181) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L529)) | `requires_review` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-012181.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012181.step1.return.json), [TD-TC-012181.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012181.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-011983 | 1 | [TD-TC-011983.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `346484592237332` | Account Number is not valid |
| TC-011983 | 2 | [TD-TC-011983.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | `346484592237332` | Account Number is not valid |
| TC-011983 | 3 | [TD-TC-011983.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | `TE  ` | Card Label (Totals) is not valid |
| TC-012006 | 1 | [TD-TC-012006.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `340134708611567` | Account Number is not valid |
| TC-012006 | 2 | [TD-TC-012006.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | `340134708611567` | Account Number is not valid |
| TC-012006 | 3 | [TD-TC-012006.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | `TE  ` | Card Label (Totals) is not valid |
| TC-011613 | 1 | [TD-TC-011613.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011613.json#L14) → `Standard Message Data Segment → AccountNumber` | `348632195076683` | Account Number is not valid |
| TC-011647 | 1 | [TD-TC-011647.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011647.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `347566328341146` | Account Number is not valid |
| TC-011647 | 2 | [TD-TC-011647.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011647.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `TE  ` | Card Label (Totals) is not valid |
| TC-011854 | 1 | [TD-TC-011854.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011854.json#L14) → `Standard Message Data Segment → AccountNumber` | `344785841368187` | Account Number is not valid |
| TC-011854 | 1 | [TD-TC-011854.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011854.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-011636 | 1 | [TD-TC-011636.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011636.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `341573014103984` | Account Number is not valid |
| TC-011636 | 2 | [TD-TC-011636.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011636.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `341573014103984` | Account Number is not valid |
| TC-011873 | 1 | [TD-TC-011873.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011873.json#L14) → `Standard Message Data Segment → AccountNumber` | `344785841368187` | Account Number is not valid |
| TC-011873 | 1 | [TD-TC-011873.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011873.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049, 004` | The Credential on File indicators are missing |
| TC-012181 | 1 | [TD-TC-012181.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012181.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | `341959089557347` | Account Number is not valid |
| TC-012181 | 2 | [TD-TC-012181.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012181.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `TE  ` | Card Label (Totals) is not valid |

### Expected behavior

- A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
- A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
- Add Table 056 sub-table 09 (MasterCard MIT/CIT category).

### Why this is a defect

- '346484592237332' has BIN 346484, which is not in the MasterCard range.
- 'TE  ' is not the CC bucket of a MasterCard Credit card.
- Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category).

### Acceptance criteria

- Correct the value as stated in the finding.

**Specification reference (ATL105, word for word):**

- Element 2 Account Number (Chapter 13), PDF p.364 (printed 13-24): "a variable length (up to 24 alphanumeric bytes) Account Number" ([ATL105 text line 21375](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21375))
- Element 13 Card Label (Chapter 13), PDF p.372 (printed 13-32): "Fixed length of four alphanumeric characters; left-aligned and space-filled" ([ATL105 text line 21792](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21792))
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08, PDF p.575 (printed Appendix I-26): "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." ([ATL105 text line 30662](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30662))
- Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02, PDF p.589 (printed Appendix I-40): "This field is required for all subsequent Credential on File transactions." ([ATL105 text line 31460](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L31460))
- Section 10.13.2.4.2 Stored Credential Use Cases, PDF p.144 (printed 10-65): "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." ([ATL105 text line 6708](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L6708))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "10 Credential on file" ([ATL105 text line 34760](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34760))

**Test data excerpt - [TC-011983](#tc-011983), step 1, `TD-TC-011983.step1.auth-only.json` (selected fields, actual then expected):**

```jsonc
// actual - line 14
"AccountNumber": "346484592237332",
// expected
"AccountNumber": "346484592237332",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
```

<a id="d6"></a>

## Defect 6: 'Different terminal' negative tests use a terminal BUYPASS does not know

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (51 in the run) · **Defect id:** C-07 (also in 27-11 (49 test cases))

<details><summary>All 51 test cases of the run with this defect (click to expand)</summary>

[TC-011629](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L17), [TC-011631](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L19), [TC-011672](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L60), [TC-011674](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L62), [TC-011714](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L97), [TC-011716](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L99), [TC-011753](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L130), [TC-011755](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L132), [TC-011791](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L162), [TC-011793](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L164), [TC-011830](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L194), [TC-011832](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L196), [TC-011869](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L226), [TC-011871](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L228), [TC-011912](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L262), [TC-011914](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L264), [TC-011938](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L286), [TC-011940](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L288), [TC-011952](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L300), [TC-011954](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L302), [TC-011967](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L315), [TC-011969](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L317), [TC-011990](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L338), [TC-011992](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L340), [TC-012015](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L363), [TC-012017](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L365), [TC-012035](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L383), [TC-012037](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L385), [TC-012055](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L403), [TC-012057](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L405), [TC-012075](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L423), [TC-012077](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L425), [TC-012095](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L443), [TC-012097](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L445), [TC-012115](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L463), [TC-012117](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L465), [TC-012135](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L483), [TC-012137](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L485), [TC-012162](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L510), [TC-012164](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L512), [TC-012177](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L525), [TC-012186](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L534), [TC-012195](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L543), [TC-012204](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L552), [TC-012212](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L560), [TC-012220](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L568), [TC-012228](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L576), [TC-012236](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L584), [TC-012450](#tc-012450), [TC-012452](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L800), [TC-012453](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L801)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-012450](#tc-012450) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L798)) | `ready` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return required Standard Message Data Segment omitted → declined | required segment 100 Standard Message Data Segment omitted | [TD-TC-012450.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012450.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-012450 | 1 | [TD-TC-012450.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012450.json) → `Standard Message Data Segment → TerminalIdentifier` | `None` | The 'different terminal' is a generated value not set up at BUYPASS |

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

[TC-012136](#tc-012136), [TC-012137](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L485), [TC-012139](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L487), [TC-012143](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L491), [TC-012145](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L493), [TC-012163](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L511), [TC-012164](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L512), [TC-012166](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L514), [TC-012170](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L518), [TC-012172](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L520)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-012136](#tc-012136) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L484)) | `requires_review` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm) | Single rule broken: Mail/Phone Authorization Only -> Mail/Phone Purchase with Sequence Number not matching the original -> declined | [TD-TC-012136.step1.moto-auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012136.step1.moto-auth-only.json), [TD-TC-012136.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012136.step2.completion.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-012136 | 2 | [TD-TC-012136.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012136.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `6020` | Completion of a Mail/Phone Authorization Only: Transaction Type to confirm |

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

**Test data excerpt - [TC-012136](#tc-012136), step 2, `TD-TC-012136.step2.completion.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // S-05: Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0.
```

<a id="d8"></a>

## Defect 8: EMV chip data is generated, not captured from a card or simulator

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 9 shown (241 in the run) · **Defect id:** I-04 (also in 27-11 (243 test cases))

<details><summary>All 241 test cases of the run with this defect (click to expand)</summary>

[TC-011613](#tc-011613), [TC-011614](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L2), [TC-011615](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L3), [TC-011616](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L4), [TC-011617](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L5), [TC-011618](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L6), [TC-011619](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L7), [TC-011620](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L8), [TC-011621](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L9), [TC-011622](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L10), [TC-011623](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L11), [TC-011624](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L12), [TC-011625](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L13), [TC-011626](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L14), [TC-011627](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L15), [TC-011628](#tc-011628), [TC-011629](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L17), [TC-011630](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L18), [TC-011631](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L19), [TC-011632](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L20), [TC-011633](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L21), [TC-011634](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L22), [TC-011635](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L23), [TC-011636](#tc-011636), [TC-011637](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L25), [TC-011638](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L26), [TC-011639](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L27), [TC-011640](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L28), [TC-011641](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L29), [TC-011642](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L30), [TC-011643](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L31), [TC-011644](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L32), [TC-011645](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L33), [TC-011646](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L34), [TC-011647](#tc-011647), [TC-011648](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L36), [TC-011649](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L37), [TC-011650](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L38), [TC-011651](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L39), [TC-011652](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L40), [TC-011653](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L41), [TC-011654](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L42), [TC-011655](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L43), [TC-011656](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L44), [TC-011657](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L45), [TC-011658](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L46), [TC-011659](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L47), [TC-011660](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L48), [TC-011661](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L49), [TC-011662](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L50), [TC-011663](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L51), [TC-011664](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L52), [TC-011665](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L53), [TC-011666](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L54), [TC-011667](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L55), [TC-011668](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L56), [TC-011669](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L57), [TC-011670](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L58), [TC-011671](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L59), [TC-011672](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L60), [TC-011673](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L61), [TC-011674](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L62), [TC-011675](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L63), [TC-011676](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L64), [TC-011677](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L65), [TC-011678](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L66), [TC-011679](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L67), [TC-011680](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L68), [TC-011681](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L69), [TC-011682](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L70), [TC-011683](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L71), [TC-011684](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L72), [TC-011685](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L73), [TC-011686](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L74), [TC-011687](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L75), [TC-011688](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L76), [TC-011689](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L77), [TC-011690](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L78), [TC-011691](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L79), [TC-011692](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L80), [TC-011693](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L81), [TC-011694](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L82), [TC-011695](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L83), [TC-011696](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L84), [TC-011697](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L85), [TC-011965](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L313), [TC-011966](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L314), [TC-011967](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L315), [TC-011968](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L316), [TC-011969](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L317), [TC-011970](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L318), [TC-011971](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L319), [TC-011972](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L320), [TC-011973](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L321), [TC-011974](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L322), [TC-011975](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L323), [TC-011976](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L324), [TC-011977](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L325), [TC-011978](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L326), [TC-011979](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L327), [TC-011980](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L328), [TC-011981](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L329), [TC-011982](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L330), [TC-011983](#tc-011983), [TC-011984](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L332), [TC-011985](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L333), [TC-011986](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L334), [TC-011987](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L335), [TC-011988](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L336), [TC-011989](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L337), [TC-011990](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L338), [TC-011991](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L339), [TC-011992](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L340), [TC-011993](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L341), [TC-011994](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L342), [TC-011995](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L343), [TC-011996](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L344), [TC-011997](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L345), [TC-011998](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L346), [TC-011999](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L347), [TC-012000](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L348), [TC-012001](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L349), [TC-012002](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L350), [TC-012003](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L351), [TC-012004](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L352), [TC-012005](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L353), [TC-012006](#tc-012006), [TC-012007](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L355), [TC-012008](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L356), [TC-012009](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L357), [TC-012010](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L358), [TC-012175](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L523), [TC-012176](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L524), [TC-012177](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L525), [TC-012178](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L526), [TC-012179](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L527), [TC-012180](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L528), [TC-012181](#tc-012181), [TC-012182](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L530), [TC-012183](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L531), [TC-012184](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L532), [TC-012185](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L533), [TC-012186](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L534), [TC-012187](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L535), [TC-012188](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L536), [TC-012189](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L537), [TC-012190](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L538), [TC-012191](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L539), [TC-012192](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L540), [TC-012242](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L590), [TC-012243](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L591), [TC-012244](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L592), [TC-012245](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L593), [TC-012246](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L594), [TC-012247](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L595), [TC-012248](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L596), [TC-012249](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L597), [TC-012268](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L616), [TC-012269](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L617), [TC-012270](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L618), [TC-012271](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L619), [TC-012282](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L630), [TC-012283](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L631), [TC-012284](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L632), [TC-012285](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L633), [TC-012296](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L644), [TC-012297](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L645), [TC-012298](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L646), [TC-012299](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L647), [TC-012300](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L648), [TC-012301](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L649), [TC-012302](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L650), [TC-012303](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L651), [TC-012319](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L667), [TC-012320](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L668), [TC-012321](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L669), [TC-012322](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L670), [TC-012333](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L681), [TC-012334](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L682), [TC-012340](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L688), [TC-012341](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L689), [TC-012342](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L690), [TC-012343](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L691), [TC-012344](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L692), [TC-012345](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L693), [TC-012346](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L694), [TC-012347](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L695), [TC-012348](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L696), [TC-012349](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L697), [TC-012350](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L698), [TC-012351](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L699), [TC-012367](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L715), [TC-012368](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L716), [TC-012369](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L717), [TC-012370](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L718), [TC-012371](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L719), [TC-012372](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L720), [TC-012373](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L721), [TC-012374](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L722), [TC-012375](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L723), [TC-012376](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L724), [TC-012377](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L725), [TC-012378](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L726), [TC-012379](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L727), [TC-012380](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L728), [TC-012381](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L729), [TC-012382](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L730), [TC-012383](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L731), [TC-012384](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L732), [TC-012385](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L733), [TC-012386](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L734), [TC-012387](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L735), [TC-012388](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L736), [TC-012389](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L737), [TC-012390](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L738), [TC-012423](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L771), [TC-012424](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L772), [TC-012425](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L773), [TC-012426](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L774), [TC-012427](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L775), [TC-012428](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L776), [TC-012429](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L777), [TC-012430](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L778), [TC-012431](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L779), [TC-012432](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L780), [TC-012433](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L781), [TC-012434](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L782), [TC-012447](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L795), [TC-012448](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L796), [TC-012449](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L797), [TC-012451](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L799), [TC-012453](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L801), [TC-012454](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L802), [TC-012455](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L803), [TC-012457](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L804), [TC-012458](#tc-012458), [TC-012459](#tc-012459), [TC-012460](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L807), [TC-012461](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L808), [TC-012463](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L810), [TC-012464](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L811)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-011628](#tc-011628) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L16)) | `needs_client_input` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-011628.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011628.step1.purchase.json), [TD-TC-011628.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011628.step2.reversal.json) |
| [TC-012458](#tc-012458) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L805)) | `needs_client_input` | BUYPASS ATL105 American Express Credit SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Prompt Code omitted → declined | Required field Prompt Code omitted | [TD-TC-012458.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012458.json) |
| [TC-012459](#tc-012459) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L806)) | `needs_client_input` | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only Required field Prompt Code sent empty → declined | Required field Prompt Code sent empty | [TD-TC-012459.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012459.json) |
| [TC-011983](#tc-011983) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L331)) | `requires_review` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-011983.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step1.auth-only.json), [TD-TC-011983.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step2.completion.json), [TD-TC-011983.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step3.totals.json) |
| [TC-012006](#tc-012006) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L354)) | `requires_review` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-012006.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step1.auth-only.json), [TD-TC-012006.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step2.completion.json), [TD-TC-012006.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step3.totals.json) |
| [TC-011613](#tc-011613) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-011613.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011613.json) |
| [TC-011647](#tc-011647) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L35)) | `requires_review` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-011647.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011647.step1.purchase.json), [TD-TC-011647.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011647.step2.totals.json) |
| [TC-011636](#tc-011636) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L24)) | `needs_client_input` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved | Valid flow: Purchase/Capture -> Purchase Reversal | [TD-TC-011636.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011636.step1.purchase.json), [TD-TC-011636.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011636.step2.reversal.json) |
| [TC-012181](#tc-012181) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L529)) | `requires_review` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-012181.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012181.step1.return.json), [TD-TC-012181.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012181.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-011628 | - | [TD-TC-011628.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011628.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-011628 | - | [TD-TC-011628.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011628.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=922B7100024060C4, 9F36=0465, 9F37=8F788B2A, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-012458 | - | [TD-TC-012458.json line 48](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012458.json#L48) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-012458 | - | [TD-TC-012458.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012458.json#L51) → `EMV Request Data Segment → EMVChipData` | `9F26=DAA4F83EF5F6161A, 9F36=88AB, 9F37=0069FA99, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-012459 | - | [TD-TC-012459.json line 59](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012459.json#L59) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-012459 | - | [TD-TC-012459.json line 62](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012459.json#L62) → `EMV Request Data Segment → EMVChipData` | `9F26=46C2EDF8CD7D1D97, 9F36=DA5C, 9F37=0DF7C5CE, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-011983 | - | [TD-TC-011983.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-011983 | - | [TD-TC-011983.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=4DE2FA22758B1264, 9F36=190A, 9F37=7BD6832A, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-012006 | - | [TD-TC-012006.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-012006 | - | [TD-TC-012006.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=49F643A025C52B50, 9F36=DFC2, 9F37=58C5A647, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-012006 | - | [TD-TC-012006.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `22 tags, CVM 9F34 = 5E0302` | Contactless chip data reuses the contact tag set |
| TC-011613 | - | [TD-TC-011613.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011613.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-011613 | - | [TD-TC-011613.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011613.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=54C73BC1742F7CE1, 9F36=76BC, 9F37=31D17796, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-011647 | - | [TD-TC-011647.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011647.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-011647 | - | [TD-TC-011647.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011647.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=15CC12BBF07569EF, 9F36=F967, 9F37=A6169A30, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-011636 | - | [TD-TC-011636.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011636.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-011636 | - | [TD-TC-011636.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011636.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=7B25183948B2C2CC, 9F36=9DCE, 9F37=8D7DFD48, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-012181 | - | [TD-TC-012181.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012181.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-012181 | - | [TD-TC-012181.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012181.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=5E99C7F607844C7A, 9F36=13CD, 9F37=09801DAC, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |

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

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 3 shown (97 in the run) · **Defect id:** S-01 (also in 27-11 (95 test cases))

<details><summary>All 97 test cases of the run with this defect (click to expand)</summary>

[TC-011854](#tc-011854), [TC-011856](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L217), [TC-011857](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L218), [TC-011858](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L219), [TC-011859](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L220), [TC-011861](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L221), [TC-011862](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L222), [TC-011863](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L223), [TC-011864](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L224), [TC-011868](#tc-011868), [TC-011869](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L226), [TC-011870](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L227), [TC-011871](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L228), [TC-011872](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L229), [TC-011873](#tc-011873), [TC-011874](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L231), [TC-011875](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L232), [TC-011876](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L233), [TC-011877](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L234), [TC-011878](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L235), [TC-011879](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L236), [TC-011880](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L237), [TC-011881](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L238), [TC-011882](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L239), [TC-011883](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L240), [TC-011884](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L241), [TC-011885](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L242), [TC-011886](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L243), [TC-011887](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L244), [TC-011888](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L245), [TC-011889](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L246), [TC-011890](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L247), [TC-011892](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L248), [TC-011893](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L249), [TC-011894](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L250), [TC-011895](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L251), [TC-011950](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L298), [TC-011951](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L299), [TC-011952](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L300), [TC-011953](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L301), [TC-011954](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L302), [TC-011955](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L303), [TC-011956](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L304), [TC-011957](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L305), [TC-011958](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L306), [TC-011959](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L307), [TC-011960](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L308), [TC-011961](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L309), [TC-011962](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L310), [TC-011963](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L311), [TC-011964](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L312), [TC-012093](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L441), [TC-012094](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L442), [TC-012095](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L443), [TC-012096](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L444), [TC-012097](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L445), [TC-012098](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L446), [TC-012099](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L447), [TC-012100](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L448), [TC-012101](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L449), [TC-012102](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L450), [TC-012103](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L451), [TC-012104](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L452), [TC-012105](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L453), [TC-012106](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L454), [TC-012107](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L455), [TC-012108](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L456), [TC-012109](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L457), [TC-012110](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L458), [TC-012111](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L459), [TC-012112](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L460), [TC-012160](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L508), [TC-012161](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L509), [TC-012162](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L510), [TC-012163](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L511), [TC-012164](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L512), [TC-012165](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L513), [TC-012166](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L514), [TC-012167](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L515), [TC-012168](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L516), [TC-012169](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L517), [TC-012170](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L518), [TC-012171](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L519), [TC-012172](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L520), [TC-012173](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L521), [TC-012174](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L522), [TC-012226](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L574), [TC-012227](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L575), [TC-012228](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L576), [TC-012229](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L577), [TC-012230](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L578), [TC-012231](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L579), [TC-012232](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L580), [TC-012233](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L581), [TC-012262](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L610), [TC-012263](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L611), [TC-012264](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L612)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-011868](#tc-011868) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L225)) | `needs_client_input` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-011868.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011868.step1.purchase.json), [TD-TC-011868.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011868.step2.reversal.json) |
| [TC-011854](#tc-011854) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L216)) | `needs_client_input` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-011854.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011854.json) |
| [TC-011873](#tc-011873) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L230)) | `needs_client_input` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture with cvv2 = true → approved | Decision table: Purchase/Capture with cvv2 = true | [TD-TC-011873.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011873.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-011868 | - | Card Discretionary Block Data (entry mode 10 steps) | `0430` | Expiry format for stored credentials is not stated |
| TC-011854 | - | Card Discretionary Block Data (entry mode 10 steps) | `0329` | Expiry format for stored credentials is not stated |
| TC-011873 | - | Card Discretionary Block Data (entry mode 10 steps) | `0329` | Expiry format for stored credentials is not stated |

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

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 2 shown (101 in the run) · **Defect id:** I-12 (also in 27-11 (102 test cases))

<details><summary>All 101 test cases of the run with this defect (click to expand)</summary>

[TC-011648](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L36), [TC-011654](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L42), [TC-011677](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L65), [TC-011696](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L84), [TC-011733](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L115), [TC-011736](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L118), [TC-011772](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L148), [TC-011775](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L151), [TC-011810](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L179), [TC-011813](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L182), [TC-011849](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L211), [TC-011852](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L214), [TC-011892](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L248), [TC-011931](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L279), [TC-011934](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L282), [TC-011949](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L297), [TC-011963](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L311), [TC-011986](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L334), [TC-011987](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L335), [TC-012009](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L357), [TC-012010](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L358), [TC-012031](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L379), [TC-012032](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L380), [TC-012051](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L399), [TC-012052](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L400), [TC-012071](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L419), [TC-012072](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L420), [TC-012091](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L439), [TC-012092](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L440), [TC-012111](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L459), [TC-012112](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L460), [TC-012131](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L479), [TC-012132](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L480), [TC-012145](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L493), [TC-012146](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L494), [TC-012147](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L495), [TC-012148](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L496), [TC-012149](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L497), [TC-012150](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L498), [TC-012151](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L499), [TC-012152](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L500), [TC-012153](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L501), [TC-012172](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L520), [TC-012173](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L521), [TC-012183](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L531), [TC-012192](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L540), [TC-012200](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L548), [TC-012209](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L557), [TC-012217](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L565), [TC-012225](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L573), [TC-012233](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L581), [TC-012241](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L589), [TC-012245](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L593), [TC-012249](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L597), [TC-012252](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L600), [TC-012255](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L603), [TC-012258](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L606), [TC-012261](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L609), [TC-012264](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L612), [TC-012267](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L615), [TC-012269](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L617), [TC-012271](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L619), [TC-012273](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L621), [TC-012275](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L623), [TC-012277](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L625), [TC-012279](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L627), [TC-012281](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L629), [TC-012283](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L631), [TC-012285](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L633), [TC-012287](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L635), [TC-012289](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L637), [TC-012291](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L639), [TC-012293](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L641), [TC-012295](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L643), [TC-012299](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L647), [TC-012303](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L651), [TC-012306](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L654), [TC-012309](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L657), [TC-012312](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L660), [TC-012315](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L663), [TC-012318](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L666), [TC-012320](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L668), [TC-012322](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L670), [TC-012324](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L672), [TC-012326](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L674), [TC-012328](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L676), [TC-012330](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L678), [TC-012332](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L680), [TC-012345](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L693), [TC-012351](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L699), [TC-012356](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L704), [TC-012361](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L709), [TC-012366](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L714), [TC-012378](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L726), [TC-012390](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L738), [TC-012402](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L750), [TC-012412](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L760), [TC-012422](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L770), [TC-012458](#tc-012458), [TC-012459](#tc-012459), [TC-012460](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L807)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-012458](#tc-012458) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L805)) | `needs_client_input` | BUYPASS ATL105 American Express Credit SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Prompt Code omitted → declined | Required field Prompt Code omitted | [TD-TC-012458.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012458.json) |
| [TC-012459](#tc-012459) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L806)) | `needs_client_input` | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only Required field Prompt Code sent empty → declined | Required field Prompt Code sent empty | [TD-TC-012459.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012459.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-012458 | 1 | [TD-TC-012458.json line 11](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012458.json#L11) → `Standard Message Data Segment → AccountNumber` | `344702613570775` | Declared stand-in (awaiting_client_value): Account Number |
| TC-012459 | 1 | [TD-TC-012459.json line 11](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012459.json#L11) → `Standard Message Data Segment → AccountNumber` | `340127095519013` | Declared stand-in (awaiting_client_value): Account Number |

### Expected behavior

- Client to supply the value; recalculate the segment length when it is filled in.

### Why it matters

- Declared stand-in: test_data_meta/TD-TC-012458.meta.json lists AccountNumber = '344702613570775' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '344702613570775'.

### Acceptance criteria

- Client to supply the value; recalculate the segment length when it is filled in.

**Test data excerpt - [TC-012458](#tc-012458), step 1, `TD-TC-012458.json` (selected fields, actual then expected):**

```jsonc
// actual - line 11
"AccountNumber": "344702613570775",
// expected
"AccountNumber": "344702613570775",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).; I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d11"></a>

## Defect 11: Other points to confirm

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 2 shown (76 in the run) · **Defect id:** S-05 (also in 27-11 (76 test cases))

<details><summary>All 76 test cases of the run with this defect (click to expand)</summary>

[TC-011638](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L26), [TC-011639](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L27), [TC-011682](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L70), [TC-011683](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L71), [TC-011723](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L105), [TC-011724](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L106), [TC-011762](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L138), [TC-011763](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L139), [TC-011800](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L169), [TC-011801](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L170), [TC-011839](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L201), [TC-011840](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L202), [TC-011879](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L236), [TC-011880](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L237), [TC-011921](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L269), [TC-011922](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L270), [TC-011968](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L316), [TC-011969](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L317), [TC-011971](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L319), [TC-011972](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L320), [TC-011973](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L321), [TC-011974](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L322), [TC-011975](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L323), [TC-011976](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L324), [TC-011977](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L325), [TC-011978](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L326), [TC-011979](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L327), [TC-011983](#tc-011983), [TC-011986](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L334), [TC-011991](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L339), [TC-011992](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L340), [TC-011994](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L342), [TC-011995](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L343), [TC-011996](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L344), [TC-011997](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L345), [TC-011998](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L346), [TC-011999](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L347), [TC-012000](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L348), [TC-012001](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L349), [TC-012002](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L350), [TC-012006](#tc-012006), [TC-012009](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L357), [TC-012024](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L372), [TC-012025](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L373), [TC-012044](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L392), [TC-012045](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L393), [TC-012064](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L412), [TC-012065](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L413), [TC-012084](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L432), [TC-012085](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L433), [TC-012104](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L452), [TC-012105](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L453), [TC-012124](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L472), [TC-012125](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L473), [TC-012369](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L717), [TC-012370](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L718), [TC-012371](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L719), [TC-012372](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L720), [TC-012373](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L721), [TC-012374](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L722), [TC-012375](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L723), [TC-012376](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L724), [TC-012381](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L729), [TC-012382](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L730), [TC-012383](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L731), [TC-012384](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L732), [TC-012385](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L733), [TC-012386](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L734), [TC-012387](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L735), [TC-012388](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L736), [TC-012399](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L747), [TC-012400](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L748), [TC-012409](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L757), [TC-012410](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L758), [TC-012419](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L767), [TC-012420](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L768)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-011983](#tc-011983) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L331)) | `requires_review` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-011983.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step1.auth-only.json), [TD-TC-011983.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step2.completion.json), [TD-TC-011983.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step3.totals.json) |
| [TC-012006](#tc-012006) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L354)) | `requires_review` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-012006.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step1.auth-only.json), [TD-TC-012006.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step2.completion.json), [TD-TC-012006.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-011983 | 2 | TD-TC-011983.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |
| TC-012006 | 2 | TD-TC-012006.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |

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

[TC-011646](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L34), [TC-011647](#tc-011647), [TC-011690](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L78), [TC-011691](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L79), [TC-011731](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L113), [TC-011732](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L114), [TC-011770](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L146), [TC-011771](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L147), [TC-011808](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L177), [TC-011809](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L178), [TC-011847](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L209), [TC-011848](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L210), [TC-011887](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L244), [TC-011888](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L245), [TC-011929](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L277), [TC-011930](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L278), [TC-011947](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L295), [TC-011948](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L296), [TC-011961](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L309), [TC-011962](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L310), [TC-011982](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L330), [TC-011983](#tc-011983), [TC-011984](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L332), [TC-012005](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L353), [TC-012006](#tc-012006), [TC-012007](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L355), [TC-012028](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L376), [TC-012029](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L377), [TC-012030](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L378), [TC-012048](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L396), [TC-012049](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L397), [TC-012050](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L398), [TC-012068](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L416), [TC-012069](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L417), [TC-012070](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L418), [TC-012088](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L436), [TC-012089](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L437), [TC-012090](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L438), [TC-012108](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L456), [TC-012109](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L457), [TC-012110](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L458), [TC-012128](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L476), [TC-012129](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L477), [TC-012130](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L478), [TC-012142](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L490), [TC-012143](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L491), [TC-012144](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L492), [TC-012169](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L517), [TC-012170](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L518), [TC-012171](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L519), [TC-012180](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L528), [TC-012181](#tc-012181), [TC-012189](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L537), [TC-012190](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L538), [TC-012198](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L546), [TC-012199](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L547), [TC-012207](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L555), [TC-012208](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L556), [TC-012215](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L563), [TC-012216](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L564), [TC-012223](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L571), [TC-012224](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L572), [TC-012231](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L579), [TC-012232](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L580), [TC-012239](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L587), [TC-012240](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L588), [TC-012243](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L591), [TC-012247](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L595), [TC-012251](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L599), [TC-012254](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L602), [TC-012257](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L605), [TC-012260](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L608), [TC-012263](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L611), [TC-012266](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L614)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-011983](#tc-011983) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L331)) | `requires_review` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-011983.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step1.auth-only.json), [TD-TC-011983.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step2.completion.json), [TD-TC-011983.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step3.totals.json) |
| [TC-012006](#tc-012006) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L354)) | `requires_review` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-012006.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step1.auth-only.json), [TD-TC-012006.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step2.completion.json), [TD-TC-012006.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step3.totals.json) |
| [TC-011647](#tc-011647) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L35)) | `requires_review` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-011647.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011647.step1.purchase.json), [TD-TC-011647.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011647.step2.totals.json) |
| [TC-012181](#tc-012181) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L529)) | `requires_review` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-012181.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012181.step1.return.json), [TD-TC-012181.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012181.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-011983 | 3 | [TD-TC-011983.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step3.totals.json#L5) → `Totals Data Segment` | `9CGZO45C, CZEEDJ9E, 7SHM3LCM` | The device version fields of the Totals Request are generated values |
| TC-012006 | 3 | [TD-TC-012006.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step3.totals.json#L5) → `Totals Data Segment` | `RGRTKZ7M, K1MCR7WT, 7W278DAZ` | The device version fields of the Totals Request are generated values |
| TC-011647 | 2 | [TD-TC-011647.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011647.step2.totals.json#L5) → `Totals Data Segment` | `QDO3WYV9, 5XAJ7QB5, CH96BYQI` | The device version fields of the Totals Request are generated values |
| TC-012181 | 2 | [TD-TC-012181.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012181.step2.totals.json#L5) → `Totals Data Segment` | `WG84AOG3, P6FMUPC0, G0D98RYG` | The device version fields of the Totals Request are generated values |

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

**Test data excerpt - [TC-011983](#tc-011983), step 3, `TD-TC-011983.step3.totals.json` (selected fields, actual then expected):**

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

[TC-011983](#tc-011983), [TC-012006](#tc-012006), [TC-012029](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L377), [TC-012049](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L397), [TC-012069](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L417), [TC-012089](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L437), [TC-012109](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L457), [TC-012129](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L477), [TC-012143](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L491), [TC-012170](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L518)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-011983](#tc-011983) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L331)) | `requires_review` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-011983.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step1.auth-only.json), [TD-TC-011983.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step2.completion.json), [TD-TC-011983.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step3.totals.json) |
| [TC-012006](#tc-012006) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L354)) | `requires_review` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-012006.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step1.auth-only.json), [TD-TC-012006.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step2.completion.json), [TD-TC-012006.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-011983 | 3 | [TD-TC-011983.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step3.totals.json#L5) → `Totals Data Segment` | `TE  ` | The Authorization Only step has no AO bucket in the totals |
| TC-012006 | 3 | [TD-TC-012006.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step3.totals.json#L5) → `Totals Data Segment` | `TE  ` | The Authorization Only step has no AO bucket in the totals |

### Expected behavior

- Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.

### Why it matters

- Section 12.6 lists Preauthorization (AO) as bucket 4, and the grand total leaves the AO bucket out. This flow has an approved Authorization Only, but only the TE bucket is sent. ATL105 says cancellations subtract from the AO bucket; it does not say whether a completed authorization stays in it.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" ([ATL105 text line 3719](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3719))

**Test data excerpt - [TC-011983](#tc-011983), step 3, `TD-TC-011983.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d14"></a>

## Defect 14: Expected Response Code not stated for a step, or several codes accepted

**Priority:** Medium · **Kind:** Test case issue to correct · **Test cases:** 2 shown (291 in the run) · **Defect id:** C-04 (also in 27-11 (299 test cases))

<details><summary>All 291 test cases of the run with this defect (click to expand)</summary>

[TC-011636](#tc-011636), [TC-011637](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L25), [TC-011638](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L26), [TC-011640](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L28), [TC-011642](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L30), [TC-011643](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L31), [TC-011644](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L32), [TC-011645](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L33), [TC-011646](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L34), [TC-011680](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L68), [TC-011681](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L69), [TC-011682](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L70), [TC-011684](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L72), [TC-011686](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L74), [TC-011687](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L75), [TC-011688](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L76), [TC-011689](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L77), [TC-011690](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L78), [TC-011698](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L86), [TC-011721](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L103), [TC-011722](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L104), [TC-011723](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L105), [TC-011725](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L107), [TC-011727](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L109), [TC-011728](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L110), [TC-011729](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L111), [TC-011730](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L112), [TC-011731](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L113), [TC-011737](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L119), [TC-011760](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L136), [TC-011761](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L137), [TC-011762](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L138), [TC-011764](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L140), [TC-011766](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L142), [TC-011767](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L143), [TC-011768](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L144), [TC-011769](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L145), [TC-011770](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L146), [TC-011798](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L167), [TC-011799](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L168), [TC-011800](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L169), [TC-011802](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L171), [TC-011804](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L173), [TC-011805](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L174), [TC-011806](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L175), [TC-011807](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L176), [TC-011808](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L177), [TC-011837](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L199), [TC-011838](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L200), [TC-011839](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L201), [TC-011841](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L203), [TC-011843](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L205), [TC-011844](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L206), [TC-011845](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L207), [TC-011846](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L208), [TC-011847](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L209), [TC-011877](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L234), [TC-011878](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L235), [TC-011879](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L236), [TC-011881](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L238), [TC-011883](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L240), [TC-011884](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L241), [TC-011885](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L242), [TC-011886](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L243), [TC-011887](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L244), [TC-011919](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L267), [TC-011920](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L268), [TC-011921](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L269), [TC-011923](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L271), [TC-011925](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L273), [TC-011926](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L274), [TC-011927](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L275), [TC-011928](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L276), [TC-011929](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L277), [TC-011935](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L283), [TC-011942](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L290), [TC-011943](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L291), [TC-011944](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L292), [TC-011945](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L293), [TC-011946](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L294), [TC-011947](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L295), [TC-011956](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L304), [TC-011957](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L305), [TC-011958](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L306), [TC-011959](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L307), [TC-011960](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L308), [TC-011961](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L309), [TC-011970](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L318), [TC-011972](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L320), [TC-011973](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L321), [TC-011976](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L324), [TC-011980](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L328), [TC-011981](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L329), [TC-011982](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L330), [TC-011993](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L341), [TC-011995](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L343), [TC-011996](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L344), [TC-011999](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L347), [TC-012003](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L351), [TC-012004](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L352), [TC-012005](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L353), [TC-012011](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L359), [TC-012018](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L366), [TC-012020](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L368), [TC-012021](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L369), [TC-012024](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L372), [TC-012026](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L374), [TC-012027](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L375), [TC-012028](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L376), [TC-012038](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L386), [TC-012040](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L388), [TC-012041](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L389), [TC-012044](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L392), [TC-012046](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L394), [TC-012047](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L395), [TC-012048](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L396), [TC-012058](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L406), [TC-012060](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L408), [TC-012061](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L409), [TC-012064](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L412), [TC-012066](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L414), [TC-012067](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L415), [TC-012068](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L416), [TC-012078](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L426), [TC-012080](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L428), [TC-012081](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L429), [TC-012084](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L432), [TC-012086](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L434), [TC-012087](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L435), [TC-012088](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L436), [TC-012098](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L446), [TC-012100](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L448), [TC-012101](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L449), [TC-012104](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L452), [TC-012106](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L454), [TC-012107](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L455), [TC-012108](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L456), [TC-012118](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L466), [TC-012120](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L468), [TC-012121](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L469), [TC-012124](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L472), [TC-012126](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L474), [TC-012127](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L475), [TC-012128](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L476), [TC-012138](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L486), [TC-012140](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L488), [TC-012141](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L489), [TC-012142](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L490), [TC-012147](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L495), [TC-012148](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L496), [TC-012149](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L497), [TC-012150](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L498), [TC-012151](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L499), [TC-012152](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L500), [TC-012153](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L501), [TC-012165](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L513), [TC-012167](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L515), [TC-012168](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L516), [TC-012169](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L517), [TC-012175](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L523), [TC-012176](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L524), [TC-012177](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L525), [TC-012178](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L526), [TC-012179](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L527), [TC-012180](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L528), [TC-012181](#tc-012181), [TC-012182](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L530), [TC-012184](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L532), [TC-012185](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L533), [TC-012186](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L534), [TC-012187](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L535), [TC-012188](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L536), [TC-012189](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L537), [TC-012190](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L538), [TC-012191](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L539), [TC-012193](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L541), [TC-012194](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L542), [TC-012195](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L543), [TC-012196](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L544), [TC-012197](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L545), [TC-012198](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L546), [TC-012199](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L547), [TC-012201](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L549), [TC-012202](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L550), [TC-012203](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L551), [TC-012204](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L552), [TC-012205](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L553), [TC-012206](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L554), [TC-012207](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L555), [TC-012208](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L556), [TC-012210](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L558), [TC-012211](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L559), [TC-012212](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L560), [TC-012213](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L561), [TC-012214](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L562), [TC-012215](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L563), [TC-012216](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L564), [TC-012218](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L566), [TC-012219](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L567), [TC-012220](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L568), [TC-012221](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L569), [TC-012222](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L570), [TC-012223](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L571), [TC-012224](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L572), [TC-012226](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L574), [TC-012227](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L575), [TC-012228](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L576), [TC-012229](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L577), [TC-012230](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L578), [TC-012231](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L579), [TC-012232](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L580), [TC-012234](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L582), [TC-012235](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L583), [TC-012236](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L584), [TC-012237](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L585), [TC-012238](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L586), [TC-012239](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L587), [TC-012240](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L588), [TC-012242](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L590), [TC-012243](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L591), [TC-012244](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L592), [TC-012246](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L594), [TC-012247](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L595), [TC-012248](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L596), [TC-012250](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L598), [TC-012251](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L599), [TC-012253](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L601), [TC-012254](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L602), [TC-012256](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L604), [TC-012257](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L605), [TC-012259](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L607), [TC-012260](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L608), [TC-012262](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L610), [TC-012263](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L611), [TC-012265](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L613), [TC-012266](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L614), [TC-012297](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L645), [TC-012301](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L649), [TC-012305](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L653), [TC-012308](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L656), [TC-012311](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L659), [TC-012314](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L662), [TC-012317](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L665), [TC-012333](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L681), [TC-012334](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L682), [TC-012335](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L683), [TC-012336](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L684), [TC-012337](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L685), [TC-012338](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L686), [TC-012339](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L687) and 41 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-011636](#tc-011636) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L24)) | `needs_client_input` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved | Valid flow: Purchase/Capture -> Purchase Reversal | [TD-TC-011636.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011636.step1.purchase.json), [TD-TC-011636.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011636.step2.reversal.json) |
| [TC-012181](#tc-012181) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L529)) | `requires_review` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-012181.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012181.step1.return.json), [TD-TC-012181.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012181.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-011636 | - | test case record [test_cases.jsonl line 24](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L24) → `expected_response.response_code (step 2)` | `expected_response.response_code (step 2)` = `null` | The test case accepts several Response Codes instead of one |
| TC-012181 | - | test case record [test_cases.jsonl line 529](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L529) → `step 1 expected_response` | `step 1 expected_response` = `null` | The test case does not state the expected Response Code |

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

## Defect 15: Same request as another test case (difference only on the device / response side)

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (1 in the run) · **Defect id:** C-08 (new in this run (0 test cases in 27-11))

<details><summary>All 1 test cases of the run with this defect (click to expand)</summary>

[TC-011873](#tc-011873)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-011873](#tc-011873) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L230)) | `needs_client_input` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture with cvv2 = true → approved | Decision table: Purchase/Capture with cvv2 = true | [TD-TC-011873.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011873.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-011873 | 1 | TD-TC-011873.json vs TD-TC-011872.json | `expected 0 vs 0` | Same request as TC-011872 (BR1_TS7_TC14) |

### Expected behavior

- Check the difference on the device / in the response; optionally use another card.

### Why it matters

- Apart from the Sequence Number the message is identical to TC-011872 (all segments compared). TC-011872 expects 0; this test expects 0. What makes the two tests different is not in the message sent to BUYPASS.

### Acceptance criteria

- Check the difference on the device or in the response; optionally use another card.

<a id="d16"></a>

## Defect 16: Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (8 in the run) · **Defect id:** S-06 (also in 27-11 (8 test cases))

<details><summary>All 8 test cases of the run with this defect (click to expand)</summary>

[TC-012181](#tc-012181), [TC-012190](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L538), [TC-012199](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L547), [TC-012208](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L556), [TC-012216](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L564), [TC-012224](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L572), [TC-012232](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L580), [TC-012240](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L588)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-012181](#tc-012181) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L529)) | `requires_review` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-012181.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012181.step1.return.json), [TD-TC-012181.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012181.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-012181 | 2 | [TD-TC-012181.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012181.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

### Why it matters

- Section 9.2: a Merchandise Return increases the count and decreases the dollar amount, so the card bucket nets to count 00001 and amount -$15.00. Card Type Total Amount (Element 15) is a fixed-length unsigned 8-digit amount and ATL105 does not say how a negative net amount is sent; the file sends 00000000.

### Acceptance criteria

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places" ([ATL105 text line 21868](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21868))

**Test data excerpt - [TC-012181](#tc-012181), step 2, `TD-TC-012181.step2.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; S-06: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
```

<a id="d17"></a>

## Defect 17: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Priority:** Low · **Kind:** Citation issue · **Test cases:** 4 shown (88 in the run) · **Defect id:** Q-03 (also in 27-11 (95 test cases))

<details><summary>All 88 test cases of the run with this defect (click to expand)</summary>

[TC-011614](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L2), [TC-011620](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L8), [TC-011621](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L9), [TC-011638](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L26), [TC-011639](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L27), [TC-011643](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L31), [TC-011657](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L45), [TC-011663](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L51), [TC-011664](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L52), [TC-011682](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L70), [TC-011683](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L71), [TC-011687](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L75), [TC-011699](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L87), [TC-011706](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L92), [TC-011723](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L105), [TC-011724](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L106), [TC-011728](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L110), [TC-011738](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L120), [TC-011745](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L125), [TC-011762](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L138), [TC-011763](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L139), [TC-011767](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L143), [TC-011776](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L152), [TC-011783](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L157), [TC-011800](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L169), [TC-011801](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L170), [TC-011805](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L174), [TC-011815](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L184), [TC-011822](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L189), [TC-011839](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L201), [TC-011840](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L202), [TC-011844](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L206), [TC-011854](#tc-011854), [TC-011861](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L221), [TC-011872](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L229), [TC-011873](#tc-011873), [TC-011879](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L236), [TC-011880](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L237), [TC-011884](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L241), [TC-011897](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L252), [TC-011904](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L257), [TC-011921](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L269), [TC-011922](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L270), [TC-011926](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L274), [TC-011976](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L324), [TC-011977](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L325), [TC-011999](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L347), [TC-012000](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L348), [TC-012024](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L372), [TC-012025](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L373), [TC-012044](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L392), [TC-012045](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L393), [TC-012064](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L412), [TC-012065](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L413), [TC-012084](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L432), [TC-012085](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L433), [TC-012104](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L452), [TC-012105](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L453), [TC-012124](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L472), [TC-012125](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L473), [TC-012373](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L721), [TC-012374](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L722), [TC-012385](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L733), [TC-012386](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L734), [TC-012399](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L747), [TC-012400](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L748), [TC-012409](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L757), [TC-012410](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L758), [TC-012419](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L767), [TC-012420](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L768), [TC-012424](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L772), [TC-012430](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L778), [TC-012447](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L795), [TC-012448](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L796), [TC-012449](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L797), [TC-012451](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L799), [TC-012452](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L800), [TC-012453](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L801), [TC-012454](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L802), [TC-012455](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L803), [TC-012457](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L804), [TC-012458](#tc-012458), [TC-012459](#tc-012459), [TC-012460](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L807), [TC-012461](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L808), [TC-012462](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L809), [TC-012463](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L810), [TC-012464](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L811)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-012458](#tc-012458) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L805)) | `needs_client_input` | BUYPASS ATL105 American Express Credit SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Prompt Code omitted → declined | Required field Prompt Code omitted | [TD-TC-012458.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012458.json) |
| [TC-012459](#tc-012459) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L806)) | `needs_client_input` | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only Required field Prompt Code sent empty → declined | Required field Prompt Code sent empty | [TD-TC-012459.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012459.json) |
| [TC-011854](#tc-011854) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L216)) | `needs_client_input` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-011854.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011854.json) |
| [TC-011873](#tc-011873) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L230)) | `needs_client_input` | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture with cvv2 = true → approved | Decision table: Purchase/Capture with cvv2 = true | [TD-TC-011873.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011873.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-012458 | - | test case record [test_cases.jsonl line 805](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L805) → `spec_basis[2]` | `spec_basis[2]` = `p.400: "Prompt Code: AN max 4"` | The quote cited for p.400 is not word-for-word in ATL105 |
| TC-012459 | - | test case record [test_cases.jsonl line 806](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L806) → `spec_basis[2]` | `spec_basis[2]` = `p.400: "Prompt Code: AN max 4"` | The quote cited for p.400 is not word-for-word in ATL105 |
| TC-011854 | - | test case record [test_cases.jsonl line 216](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L216) → `spec_basis[12]` | `spec_basis[12]` = `p.153: "stored credential POS Entry Mode value of '10'"` | The quote cited for p.153 is not word-for-word in ATL105 |
| TC-011873 | - | test case record [test_cases.jsonl line 230](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L230) → `spec_basis[2]` | `spec_basis[2]` = `p.572: "Length Sub-Table an1 Valid Values:"1" = FD uComm Gateway Data"` | The quote cited for p.572 is not word-for-word in ATL105 |
| TC-011873 | - | test case record [test_cases.jsonl line 230](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L230) → `spec_basis[4]` | `spec_basis[4]` = p.632: "0 = False 1 = True Sub Table ID "04" Local Tax Included Indicator Field Attributes Description Sub-Table an2 Fixed Value:" | The quote cited for p.632 is not word-for-word in ATL105 |
| TC-011873 | - | test case record [test_cases.jsonl line 230](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L230) → `spec_basis[5]` | `spec_basis[5]` = p.633: "Sub Table ID "10" Other Tax Included Indicator Field Attributes Description Sub-Table an2 Fixed Value:" | The quote cited for p.633 is not word-for-word in ATL105 |

### Expected behavior

- Quote the text exactly as it appears: "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters).".
- Quote the text exactly as it appears on the page.

### Why it matters

- The test case quotes "Prompt Code: AN max 4" for p.400. Not word-for-word: all its words are on the cited page, but not in this form.
- The test case quotes "Length Sub-Table an1 Valid Values:"1" = FD uComm Gateway Data" for p.572. Not word-for-word: all its words are on the cited page, but not in this form.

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
| Information | Join Account Number and expiry with '=' in the wire message | [TC-011628](#tc-011628), [TC-011868](#tc-011868), [TC-011983](#tc-011983), [TC-012006](#tc-012006), [TC-012136](#tc-012136), [TC-011636](#tc-011636) | `349839402248133 / 3004` | [TD-TC-011628.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011628.step2.reversal.json#L14), [TD-TC-011628.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011628.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 349839402248133=3004. No change in the test data. |
| Intended violation of a negative test (correct) | Step 2: same sequence number as the original - check failed | [TC-011628](#tc-011628), [TC-011868](#tc-011868), [TC-012136](#tc-012136) | `000002` | [TD-TC-011628.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011628.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `116281`). |
| Intended violation of a negative test (correct) | Prompt Code is empty | [TC-012458](#tc-012458), [TC-012459](#tc-012459) | `(empty)` | [TD-TC-012458.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012458.json#L10) → `Standard Message Data Segment → PromptCode` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Prompt Code.`). |
| Intended violation of a negative test (correct) | Segment 100 is missing | [TC-012450](#tc-012450) | `(absent)` | TD-TC-012450.json | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Add Segment 100.`). |

<a id="test-data"></a>

## Test data - actual and expected, per test case

For each test case: its findings (actual value, where it is, what it should be), the test data as delivered (click to expand) and the expected test data - the same file with every change; each changed line ends with a `//` comment naming the defect id. Values in `<...>` must come from the client, BUYPASS or the previous response.

<a id="tc-011628"></a>

### TC-011628 (BR1_TS1_TC18) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8020` (Purchase reversal), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 16](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L16) · **Every field against ATL105:** [Result_MD_Folder/TC-011628.md](Result_MD_Folder/TC-011628.md) · **Step-by-step guide:** [TC-011628-Manual-Validation.md](Manual%20Validation/TC-011628-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Account Number is not valid | Test data defect | `349839402248133` | [TD-TC-011628.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011628.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-09 | Account Number is not valid | Test data defect | `349839402248133` | [TD-TC-011628.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011628.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-011628.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011628.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=922B7100024060C4, 9F36=0465, 9F37=8F788B2A, 95=8000008000` | [TD-TC-011628.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011628.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-011628.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011628.step1.purchase.json#L9), [TD-TC-011628.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011628.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-011628.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011628.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `116281`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `349839402248133 / 3004` | [TD-TC-011628.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011628.step2.reversal.json#L14), [TD-TC-011628.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011628.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 349839402248133=3004. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-011628.step1.purchase.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "082",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "349839402248133",
      "CardDiscretionaryBlockData": "300420189630340",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "116281",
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
      "SegmentLength": "0202",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "145",
      "EMVChipData": "01435F2A0208405F340101820258008406A00000002501950580000080009A032601059C01009F02060000000015009F03060000000000009F0606A000000025019F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608922B7100024060C49F2701809F3303E0F0C89F34035E03029F3501229F360204659F37048F788B2A9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-011628.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "082",  // I-01: recalculate: 069 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "349839402248133",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "300420189630340",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "116281",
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
      "SegmentLength": "0202",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "145",
      "EMVChipData": "01435F2A0208405F340101820258008406A00000002501950580000080009A032601059C01009F02060000000015009F03060000000000009F0606A000000025019F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608922B7100024060C49F2701809F3303E0F0C89F34035E03029F3501229F360204659F37048F788B2A9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-011628.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "349839402248133",
      "CardDiscretionaryBlockData": "3004",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "OPSMRH",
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

<details open><summary>Test data - expected, step 2: TD-TC-011628.step2.reversal.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "077",  // I-01: recalculate: 064 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "020"
      },
      "AccountNumber": "349839402248133",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "3004",  // INFO: the wire message sends AccountNumber '=' this value: 349839402248133=3004
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('116281') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "OPSMRH",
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

<a id="tc-011868"></a>

### TC-011868 (BR1_TS7_TC10) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8020` (Purchase reversal), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 225](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L225) · **Every field against ATL105:** [Result_MD_Folder/TC-011868.md](Result_MD_Folder/TC-011868.md) · **Step-by-step guide:** [TC-011868-Manual-Validation.md](Manual%20Validation/TC-011868-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Account Number is not valid | Test data defect | `342231529774190` | [TD-TC-011868.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011868.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-011868.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011868.step1.purchase.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| D-09 | Account Number is not valid | Test data defect | `342231529774190` | [TD-TC-011868.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011868.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-011868.step2.reversal.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011868.step2.reversal.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-011868.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011868.step1.purchase.json#L9), [TD-TC-011868.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011868.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0430` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-011868.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011868.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `118681`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `342231529774190 / 3004` | [TD-TC-011868.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011868.step2.reversal.json#L14), [TD-TC-011868.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011868.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 342231529774190=3004. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-011868.step1.purchase.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "071",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "342231529774190",
      "CardDiscretionaryBlockData": "0430",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "118681",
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

<details open><summary>Test data - expected, step 1: TD-TC-011868.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "071",  // I-01: recalculate: 058 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "342231529774190",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "0430",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "118681",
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

<details><summary>Test data - actual, step 2: TD-TC-011868.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "342231529774190",
      "CardDiscretionaryBlockData": "3004",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "LQCNZS",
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

<details open><summary>Test data - expected, step 2: TD-TC-011868.step2.reversal.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "077",  // I-01: recalculate: 064 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "020"
      },
      "AccountNumber": "342231529774190",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "3004",  // INFO: the wire message sends AccountNumber '=' this value: 342231529774190=3004
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('118681') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "LQCNZS",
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

<a id="tc-012458"></a>

### TC-012458 (BR1_TS147_TC1) - Required field Prompt Code omitted

**Test name:** BUYPASS ATL105 American Express Credit SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Prompt Code omitted → declined. **What the test does:** step 1 sends `` (?), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 805](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L805) · **Every field against ATL105:** [Result_MD_Folder/TC-012458.md](Result_MD_Folder/TC-012458.md) · **Step-by-step guide:** [TC-012458-Manual-Validation.md](Manual%20Validation/TC-012458-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Account Number is not valid | Test data defect | `344702613570775` | [TD-TC-012458.json line 11](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012458.json#L11) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `0330` | [TD-TC-012458.json line 12](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012458.json#L12) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| Q-03 | The quote cited for p.400 is not word-for-word in ATL105 | Citation issue | `spec_basis[2]` = `p.400: "Prompt Code: AN max 4"` | test case record [test_cases.jsonl line 805](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L805) → `spec_basis[2]` | Quote the text exactly as it appears: "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters).". |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-012458.json line 48](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012458.json#L48) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=DAA4F83EF5F6161A, 9F36=88AB, 9F37=0069FA99, 95=8000008000` | [TD-TC-012458.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012458.json#L51) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `KC47645707001` | [TD-TC-012458.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012458.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `344702613570775` | [TD-TC-012458.json line 11](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012458.json#L11) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Prompt Code is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-012458.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012458.json#L10) → `Standard Message Data Segment → PromptCode` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Prompt Code.`). |

<details><summary>Test data - actual, step 1: TD-TC-012458.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "067",
      "InformationByte": "0",
      "TerminalIdentifier": "KC47645707001",
      "PromptCode": "",
      "AccountNumber": "344702613570775",
      "CardDiscretionaryBlockData": "0330",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "124581",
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
      "SegmentLength": "0202",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "145",
      "EMVChipData": "01435F2A0208405F340101820258008406A00000002501950580000080009A032601239C01009F02060000000015009F03060000000000009F0606A000000025019F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608DAA4F83EF5F6161A9F2701809F3303E0F0C89F34035E03029F3501229F360288AB9F37040069FA999F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-012458.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "067",  // D-13/I-01: recalculate: 050 + length of the track data + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": "",  // N-01: different from step None ('Populate Prompt Code.') on purpose - the rule this negative test breaks; keep
      "AccountNumber": "344702613570775",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "<Track 2 data after '=': 3003 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 3003 (YYMM), service code, discretionary data - from the client's test card
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "124581",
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
      "SegmentLength": "0202",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "145",
      "EMVChipData": "01435F2A0208405F340101820258008406A00000002501950580000080009A032601239C01009F02060000000015009F03060000000000009F0606A000000025019F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608DAA4F83EF5F6161A9F2701809F3303E0F0C89F34035E03029F3501229F360288AB9F37040069FA999F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-012459"></a>

### TC-012459 (BR1_TS173_TC1) - Required field Prompt Code sent empty

**Test name:** BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only Required field Prompt Code sent empty → declined. **What the test does:** step 1 sends `` (?), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 806](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L806) · **Every field against ATL105:** [Result_MD_Folder/TC-012459.md](Result_MD_Folder/TC-012459.md) · **Step-by-step guide:** [TC-012459-Manual-Validation.md](Manual%20Validation/TC-012459-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Account Number is not valid | Test data defect | `340127095519013` | [TD-TC-012459.json line 11](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012459.json#L11) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `1029` | [TD-TC-012459.json line 12](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012459.json#L12) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| Q-03 | The quote cited for p.400 is not word-for-word in ATL105 | Citation issue | `spec_basis[2]` = `p.400: "Prompt Code: AN max 4"` | test case record [test_cases.jsonl line 806](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L806) → `spec_basis[2]` | Quote the text exactly as it appears: "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters).". |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-012459.json line 59](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012459.json#L59) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=46C2EDF8CD7D1D97, 9F36=DA5C, 9F37=0DF7C5CE, 95=8000008000` | [TD-TC-012459.json line 62](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012459.json#L62) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `VZ15598162001` | [TD-TC-012459.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012459.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `340127095519013` | [TD-TC-012459.json line 11](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012459.json#L11) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Prompt Code is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-012459.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012459.json#L10) → `Standard Message Data Segment → PromptCode` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Prompt Code.`). |

<details><summary>Test data - actual, step 1: TD-TC-012459.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "069",
      "InformationByte": "0",
      "TerminalIdentifier": "VZ15598162001",
      "PromptCode": "",
      "AccountNumber": "340127095519013",
      "CardDiscretionaryBlockData": "1029",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "01",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "124591",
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
          "VariableInformation": "051"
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
      "SegmentLength": "0202",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "145",
      "EMVChipData": "01435F2A0208405F340101820258008406A00000002501950580000080009A032601209C01009F02060000000015009F03060000000000009F0606A000000025019F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260846C2EDF8CD7D1D979F2701809F3303E0F0C89F34035E03029F3501229F3602DA5C9F37040DF7C5CE9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-012459.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "069",  // D-13/I-01: recalculate: 052 + length of the track data + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": "",  // N-01: different from step None ('Populate Prompt Code.') on purpose - the rule this negative test breaks; keep
      "AccountNumber": "340127095519013",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "<Track 2 data after '=': 2910 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 2910 (YYMM), service code, discretionary data - from the client's test card
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "01",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "124591",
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
          "VariableInformation": "051"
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
      "SegmentLength": "0202",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "145",
      "EMVChipData": "01435F2A0208405F340101820258008406A00000002501950580000080009A032601209C01009F02060000000015009F03060000000000009F0606A000000025019F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260846C2EDF8CD7D1D979F2701809F3303E0F0C89F34035E03029F3501229F3602DA5C9F37040DF7C5CE9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-011983"></a>

### TC-011983 (BR1_TS11_TC20) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3020` (POS Authorization Only), expected Response Code `2`; step 2 sends `0020` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 331](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L331) · **Every field against ATL105:** [Result_MD_Folder/TC-011983.md](Result_MD_Folder/TC-011983.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Account Number is not valid | Test data defect | `346484592237332` | [TD-TC-011983.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-11 | Account Number is not valid | Test data defect | `346484592237332` | [TD-TC-011983.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-11 | Card Label (Totals) is not valid | Test data defect | `TE  ` | [TD-TC-011983.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-011983.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-011983.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=4DE2FA22758B1264, 9F36=190A, 9F37=7BD6832A, 95=8000008000` | [TD-TC-011983.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `9CGZO45C, CZEEDJ9E, 7SHM3LCM` | [TD-TC-011983.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-011983.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step1.auth-only.json#L9), [TD-TC-011983.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-011983.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `TE  ` | [TD-TC-011983.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `346484592237332 / 3012` | [TD-TC-011983.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step2.completion.json#L14), [TD-TC-011983.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 346484592237332=3012. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-011983.step1.auth-only.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "082",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "020"
      },
      "AccountNumber": "346484592237332",
      "CardDiscretionaryBlockData": "301220107023819",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "119831",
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
      "SegmentLength": "0202",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "145",
      "EMVChipData": "01435F2A0208405F340101820258008406A00000002501950580000080009A032601219C01009F02060000000015009F03060000000000009F0606A000000025019F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26084DE2FA22758B12649F2701809F3303E0F0C89F34035E03029F3501229F3602190A9F37047BD6832A9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-011983.step1.auth-only.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "082",  // I-01: recalculate: 069 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "020"
      },
      "AccountNumber": "346484592237332",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "301220107023819",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "119831",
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
      "SegmentLength": "0202",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "145",
      "EMVChipData": "01435F2A0208405F340101820258008406A00000002501950580000080009A032601219C01009F02060000000015009F03060000000000009F0606A000000025019F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26084DE2FA22758B12649F2701809F3303E0F0C89F34035E03029F3501229F3602190A9F37047BD6832A9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-011983.step2.completion.json (click to expand)</summary>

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
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "346484592237332",
      "CardDiscretionaryBlockData": "3012",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "119831",
      "ApprovalNumber": "3Y50XH",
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

<details open><summary>Test data - expected, step 2: TD-TC-011983.step2.completion.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "077",  // I-01: recalculate: 064 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "346484592237332",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "3012",  // INFO: the wire message sends AccountNumber '=' this value: 346484592237332=3012
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "119831",
      "ApprovalNumber": "3Y50XH",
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

<details><summary>Test data - actual, step 3: TD-TC-011983.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "9CGZO45C",
      "SoftwareVersion": "CZEEDJ9E",
      "FirmwareVersion": "7SHM3LCM",
      "SequenceNumber": "119832",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "TE  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 3: TD-TC-011983.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "9CGZO45C",
      "SoftwareVersion": "CZEEDJ9E",
      "FirmwareVersion": "7SHM3LCM",
      "SequenceNumber": "119832",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "TE  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<a id="tc-012006"></a>

### TC-012006 (BR1_TS12_TC20) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3020` (POS Authorization Only), expected Response Code `2`; step 2 sends `0020` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 354](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L354) · **Every field against ATL105:** [Result_MD_Folder/TC-012006.md](Result_MD_Folder/TC-012006.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Account Number is not valid | Test data defect | `340134708611567` | [TD-TC-012006.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-11 | Account Number is not valid | Test data defect | `340134708611567` | [TD-TC-012006.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-11 | Card Label (Totals) is not valid | Test data defect | `TE  ` | [TD-TC-012006.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-012006.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-012006.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=49F643A025C52B50, 9F36=DFC2, 9F37=58C5A647, 95=8000008000` | [TD-TC-012006.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-04 | Contactless chip data reuses the contact tag set | Awaiting client input / run-time value | `22 tags, CVM 9F34 = 5E0302` | [TD-TC-012006.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `RGRTKZ7M, K1MCR7WT, 7W278DAZ` | [TD-TC-012006.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-012006.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step1.auth-only.json#L9), [TD-TC-012006.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-012006.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `TE  ` | [TD-TC-012006.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `340134708611567 / 3203` | [TD-TC-012006.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step2.completion.json#L14), [TD-TC-012006.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 340134708611567=3203. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-012006.step1.auth-only.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "082",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "020"
      },
      "AccountNumber": "340134708611567",
      "CardDiscretionaryBlockData": "320320142053789",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "120061",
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
      "SegmentLength": "0202",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "145",
      "EMVChipData": "01435F2A0208405F340101820258008406A00000002501950580000080009A032601219C01009F02060000000015009F03060000000000009F0606A000000025019F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260849F643A025C52B509F2701809F3303E0F0C89F34035E03029F3501229F3602DFC29F370458C5A6479F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-012006.step1.auth-only.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "082",  // I-01: recalculate: 069 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "020"
      },
      "AccountNumber": "340134708611567",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "320320142053789",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "120061",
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
      "SegmentLength": "0202",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "145",
      "EMVChipData": "01435F2A0208405F340101820258008406A00000002501950580000080009A032601219C01009F02060000000015009F03060000000000009F0606A000000025019F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260849F643A025C52B509F2701809F3303E0F0C89F34035E03029F3501229F3602DFC29F370458C5A6479F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-012006.step2.completion.json (click to expand)</summary>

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
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "340134708611567",
      "CardDiscretionaryBlockData": "3203",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "120061",
      "ApprovalNumber": "SPU4SI",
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

<details open><summary>Test data - expected, step 2: TD-TC-012006.step2.completion.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "077",  // I-01: recalculate: 064 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "340134708611567",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "3203",  // INFO: the wire message sends AccountNumber '=' this value: 340134708611567=3203
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "120061",
      "ApprovalNumber": "SPU4SI",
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

<details><summary>Test data - actual, step 3: TD-TC-012006.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "RGRTKZ7M",
      "SoftwareVersion": "K1MCR7WT",
      "FirmwareVersion": "7W278DAZ",
      "SequenceNumber": "120062",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "TE  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 3: TD-TC-012006.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "RGRTKZ7M",
      "SoftwareVersion": "K1MCR7WT",
      "FirmwareVersion": "7W278DAZ",
      "SequenceNumber": "120062",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "TE  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<a id="tc-011613"></a>

### TC-011613 (BR1_TS1_TC3) - Happy path: Purchase/Capture approved

**Test name:** BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L1) · **Every field against ATL105:** [Result_MD_Folder/TC-011613.md](Result_MD_Folder/TC-011613.md) · **Step-by-step guide:** [TC-011613-Manual-Validation.md](Manual%20Validation/TC-011613-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Account Number is not valid | Test data defect | `348632195076683` | [TD-TC-011613.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011613.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-011613.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011613.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=54C73BC1742F7CE1, 9F36=76BC, 9F37=31D17796, 95=8000008000` | [TD-TC-011613.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011613.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-011613.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011613.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |

<details><summary>Test data - actual, step 1: TD-TC-011613.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "082",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "348632195076683",
      "CardDiscretionaryBlockData": "280820136098417",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "116131",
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
      "SegmentLength": "0202",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "145",
      "EMVChipData": "01435F2A0208405F340101820258008406A00000002501950580000080009A032601049C01009F02060000000015009F03060000000000009F0606A000000025019F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260854C73BC1742F7CE19F2701809F3303E0F0C89F34035E03029F3501229F360276BC9F370431D177969F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-011613.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "082",  // I-01: recalculate: 069 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "348632195076683",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "280820136098417",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "116131",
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
      "SegmentLength": "0202",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "145",
      "EMVChipData": "01435F2A0208405F340101820258008406A00000002501950580000080009A032601049C01009F02060000000015009F03060000000000009F0606A000000025019F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260854C73BC1742F7CE19F2701809F3303E0F0C89F34035E03029F3501229F360276BC9F370431D177969F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-011647"></a>

### TC-011647 (BR1_TS1_TC37) - Running total / state: Purchase/Capture approved -> Totals Request

**Test name:** BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 35](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L35) · **Every field against ATL105:** [Result_MD_Folder/TC-011647.md](Result_MD_Folder/TC-011647.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Account Number is not valid | Test data defect | `347566328341146` | [TD-TC-011647.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011647.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-11 | Card Label (Totals) is not valid | Test data defect | `TE  ` | [TD-TC-011647.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011647.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-011647.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011647.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=15CC12BBF07569EF, 9F36=F967, 9F37=A6169A30, 95=8000008000` | [TD-TC-011647.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011647.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `QDO3WYV9, 5XAJ7QB5, CH96BYQI` | [TD-TC-011647.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011647.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-011647.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011647.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |

<details><summary>Test data - actual, step 1: TD-TC-011647.step1.purchase.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "082",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "347566328341146",
      "CardDiscretionaryBlockData": "270620159334708",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "116471",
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
      "SegmentLength": "0202",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "145",
      "EMVChipData": "01435F2A0208405F340101820258008406A00000002501950580000080009A032601029C01009F02060000000015009F03060000000000009F0606A000000025019F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260815CC12BBF07569EF9F2701809F3303E0F0C89F34035E03029F3501229F3602F9679F3704A6169A309F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-011647.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "082",  // I-01: recalculate: 069 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "347566328341146",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "270620159334708",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "116471",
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
      "SegmentLength": "0202",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "145",
      "EMVChipData": "01435F2A0208405F340101820258008406A00000002501950580000080009A032601029C01009F02060000000015009F03060000000000009F0606A000000025019F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260815CC12BBF07569EF9F2701809F3303E0F0C89F34035E03029F3501229F3602F9679F3704A6169A309F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-011647.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "QDO3WYV9",
      "SoftwareVersion": "5XAJ7QB5",
      "FirmwareVersion": "CH96BYQI",
      "SequenceNumber": "116472",
      "CurrencyCode": "840",
      "GrandTotal": "00001500",
      "CardLabel": "TE  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00001500"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-011647.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "QDO3WYV9",
      "SoftwareVersion": "5XAJ7QB5",
      "FirmwareVersion": "CH96BYQI",
      "SequenceNumber": "116472",
      "CurrencyCode": "840",
      "GrandTotal": "00001500",
      "CardLabel": "TE  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00001500"
    }
  }
}
```

</details>

<a id="tc-011854"></a>

### TC-011854 (BR1_TS7_TC1) - Happy path: Purchase/Capture approved

**Test name:** BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 216](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L216) · **Every field against ATL105:** [Result_MD_Folder/TC-011854.md](Result_MD_Folder/TC-011854.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Account Number is not valid | Test data defect | `344785841368187` | [TD-TC-011854.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011854.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-11 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-011854.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011854.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| Q-03 | The quote cited for p.153 is not word-for-word in ATL105 | Citation issue | `spec_basis[12]` = `p.153: "stored credential POS Entry Mode value of '10'"` | test case record [test_cases.jsonl line 216](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L216) → `spec_basis[12]` | Quote the text exactly as it appears on the page. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-011854.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011854.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0329` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |

<details><summary>Test data - actual, step 1: TD-TC-011854.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "071",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "344785841368187",
      "CardDiscretionaryBlockData": "0329",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "118541",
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

<details open><summary>Test data - expected, step 1: TD-TC-011854.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "071",  // I-01: recalculate: 058 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "344785841368187",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "0329",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "118541",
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

<a id="tc-012450"></a>

### TC-012450 (BR1_TS21_TC1) - required segment 100 Standard Message Data Segment omitted

**Test name:** BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return required Standard Message Data Segment omitted → declined. **What the test does:** step 1 sends `` (?), expected Response Code `1`.

**Status:** `ready` · **AI result:** REVIEW - Yes, after the points to confirm are answered · **Test case record:** [test_cases.jsonl line 798](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L798) · **Every field against ATL105:** [Result_MD_Folder/TC-012450.md](Result_MD_Folder/TC-012450.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| C-07 | The 'different terminal' is a generated value not set up at BUYPASS | To confirm with BUYPASS / SME | `None` | [TD-TC-012450.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012450.json) → `Standard Message Data Segment → TerminalIdentifier` | Use a second real terminal of the same merchant. |
| N-01 | Segment 100 is missing | Intended violation of a negative test (correct) | `(absent)` | TD-TC-012450.json | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Add Segment 100.`). |

<details><summary>Test data - actual, step 1: TD-TC-012450.json (click to expand)</summary>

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
      "SegmentLength": "0202",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "145",
      "EMVChipData": "01435F2A0208405F340101820258008406A00000002501950580000080009A032601069C01209F02060000000000009F03060000000000009F0606A000000025019F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260887F9850E5A4A6F579F2701809F3303E0F0C89F34035E03029F3501229F36022F5D9F3704FF1FFDB99F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-012450.json (changed lines end with //)</summary>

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
      "SegmentLength": "0202",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "145",
      "EMVChipData": "01435F2A0208405F340101820258008406A00000002501950580000080009A032601069C01209F02060000000000009F03060000000000009F0606A000000025019F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260887F9850E5A4A6F579F2701809F3303E0F0C89F34035E03029F3501229F36022F5D9F3704FF1FFDB99F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-012136"></a>

### TC-012136 (BR1_TS19_TC4) - Single rule broken: Mail/Phone Authorization Only -> Mail/Phone Purchase with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `B020` (Mail/Phone Authorization Only), expected Response Code `2`; step 2 sends `6020` (Mail/Phone Purchase), expected Response Code `1`.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 484](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L484) · **Every field against ATL105:** [Result_MD_Folder/TC-012136.md](Result_MD_Folder/TC-012136.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Account Number is not valid | Test data defect | `349179193582691` | [TD-TC-012136.step1.moto-auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012136.step1.moto-auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-09 | Account Number is not valid | Test data defect | `349179193582691` | [TD-TC-012136.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012136.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-012136.step1.moto-auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012136.step1.moto-auth-only.json#L9), [TD-TC-012136.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012136.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-05 | Completion of a Mail/Phone Authorization Only: Transaction Type to confirm | To confirm with BUYPASS / SME | `6020` | [TD-TC-012136.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012136.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-012136.step2.completion.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012136.step2.completion.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `121361`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `349179193582691 / 3106` | [TD-TC-012136.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012136.step2.completion.json#L14), [TD-TC-012136.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012136.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 349179193582691=3106. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-012136.step1.moto-auth-only.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "071",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "B",
        "CardType": "020"
      },
      "AccountNumber": "349179193582691",
      "CardDiscretionaryBlockData": "0631",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "121361",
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

<details open><summary>Test data - expected, step 1: TD-TC-012136.step1.moto-auth-only.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "071",  // I-01: recalculate: 058 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "B",
        "CardType": "020"
      },
      "AccountNumber": "349179193582691",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "0631",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "121361",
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

<details><summary>Test data - actual, step 2: TD-TC-012136.step2.completion.json (click to expand)</summary>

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
        "TransactionType": "6",
        "CardType": "020"
      },
      "AccountNumber": "349179193582691",
      "CardDiscretionaryBlockData": "3106",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "R4D73P",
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

<details open><summary>Test data - expected, step 2: TD-TC-012136.step2.completion.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "077",  // I-01: recalculate: 064 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // S-05: Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0.
        "TransactionType": "6",
        "CardType": "020"
      },
      "AccountNumber": "349179193582691",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "3106",  // INFO: the wire message sends AccountNumber '=' this value: 349179193582691=3106
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('121361') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "R4D73P",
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

<a id="tc-011636"></a>

### TC-011636 (BR1_TS1_TC26) - Valid flow: Purchase/Capture -> Purchase Reversal

**Test name:** BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8020` (Purchase reversal), expected Response Code 0/2.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 24](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L24) · **Every field against ATL105:** [Result_MD_Folder/TC-011636.md](Result_MD_Folder/TC-011636.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Account Number is not valid | Test data defect | `341573014103984` | [TD-TC-011636.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011636.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-11 | Account Number is not valid | Test data defect | `341573014103984` | [TD-TC-011636.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011636.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 2)` = `null` | test case record [test_cases.jsonl line 24](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L24) → `expected_response.response_code (step 2)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-011636.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011636.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=7B25183948B2C2CC, 9F36=9DCE, 9F37=8D7DFD48, 95=8000008000` | [TD-TC-011636.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011636.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-011636.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011636.step1.purchase.json#L9), [TD-TC-011636.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011636.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `341573014103984 / 2911` | [TD-TC-011636.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011636.step2.reversal.json#L14), [TD-TC-011636.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011636.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 341573014103984=2911. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-011636.step1.purchase.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "082",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "341573014103984",
      "CardDiscretionaryBlockData": "291120122281130",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "116361",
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
      "SegmentLength": "0202",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "145",
      "EMVChipData": "01435F2A0208405F340101820258008406A00000002501950580000080009A032601069C01009F02060000000015009F03060000000000009F0606A000000025019F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26087B25183948B2C2CC9F2701809F3303E0F0C89F34035E03029F3501229F36029DCE9F37048D7DFD489F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-011636.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "082",  // I-01: recalculate: 069 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "341573014103984",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "291120122281130",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "116361",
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
      "SegmentLength": "0202",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "145",
      "EMVChipData": "01435F2A0208405F340101820258008406A00000002501950580000080009A032601069C01009F02060000000015009F03060000000000009F0606A000000025019F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26087B25183948B2C2CC9F2701809F3303E0F0C89F34035E03029F3501229F36029DCE9F37048D7DFD489F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-011636.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "341573014103984",
      "CardDiscretionaryBlockData": "2911",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "116361",
      "ApprovalNumber": "DT89UP",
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

<details open><summary>Test data - expected, step 2: TD-TC-011636.step2.reversal.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "077",  // I-01: recalculate: 064 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "020"
      },
      "AccountNumber": "341573014103984",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "2911",  // INFO: the wire message sends AccountNumber '=' this value: 341573014103984=2911
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "116361",
      "ApprovalNumber": "DT89UP",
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

<a id="tc-011873"></a>

### TC-011873 (BR1_TS7_TC15) - Decision table: Purchase/Capture with cvv2 = true

**Test name:** BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture with cvv2 = true → approved. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 230](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L230) · **Every field against ATL105:** [Result_MD_Folder/TC-011873.md](Result_MD_Folder/TC-011873.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Account Number is not valid | Test data defect | `344785841368187` | [TD-TC-011873.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011873.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-11 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049, 004` | [TD-TC-011873.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011873.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| Q-03 | The quote cited for p.572 is not word-for-word in ATL105 | Citation issue | `spec_basis[2]` = `p.572: "Length Sub-Table an1 Valid Values:"1" = FD uComm Gateway Data"` | test case record [test_cases.jsonl line 230](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L230) → `spec_basis[2]` | Quote the text exactly as it appears on the page. |
| Q-03 | The quote cited for p.632 is not word-for-word in ATL105 | Citation issue | `spec_basis[4]` = p.632: "0 = False 1 = True Sub Table ID "04" Local Tax Included Indicator Field Attributes Description Sub-Table an2 Fixed Value:" | test case record [test_cases.jsonl line 230](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L230) → `spec_basis[4]` | Quote the text exactly as it appears on the page. |
| Q-03 | The quote cited for p.633 is not word-for-word in ATL105 | Citation issue | `spec_basis[5]` = p.633: "Sub Table ID "10" Other Tax Included Indicator Field Attributes Description Sub-Table an2 Fixed Value:" | test case record [test_cases.jsonl line 230](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L230) → `spec_basis[5]` | Quote the text exactly as it appears on the page. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-011873.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011873.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0329` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |
| C-08 | Same request as TC-011872 (BR1_TS7_TC14) | To confirm with BUYPASS / SME | `expected 0 vs 0` | TD-TC-011873.json vs TD-TC-011872.json | Check the difference on the device / in the response; optionally use another card. |

<details><summary>Test data - actual, step 1: TD-TC-011873.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "071",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "344785841368187",
      "CardDiscretionaryBlockData": "0329",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "118731",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "074",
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
        },
        {
          "VariableInformationIndicator": "004",
          "VariableInformationLength": "004",
          "VariableInformation": "2697"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-011873.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "071",  // I-01: recalculate: 058 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "344785841368187",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "0329",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "118731",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {  // D-11: Add Table 056 sub-table 09 (MasterCard MIT/CIT category).
      "SegmentType": "111",
      "SegmentLength": "074",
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
        },
        {
          "VariableInformationIndicator": "004",
          "VariableInformationLength": "004",
          "VariableInformation": "2697"
        }
      ]
    }
  }
}
```

</details>

<a id="tc-012181"></a>

### TC-012181 (BR1_TS21_TC8) - Running total / state: Merchandise Return approved -> Totals Request

**Test name:** BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `7020` (Merchandise return), expected Response Code 0/2; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 529](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L529) · **Every field against ATL105:** [Result_MD_Folder/TC-012181.md](Result_MD_Folder/TC-012181.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Account Number is not valid | Test data defect | `341959089557347` | [TD-TC-012181.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012181.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-11 | Card Label (Totals) is not valid | Test data defect | `TE  ` | [TD-TC-012181.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012181.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 1 expected_response` = `null` | test case record [test_cases.jsonl line 529](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L529) → `step 1 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-012181.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012181.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=5E99C7F607844C7A, 9F36=13CD, 9F37=09801DAC, 95=8000008000` | [TD-TC-012181.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012181.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `WG84AOG3, P6FMUPC0, G0D98RYG` | [TD-TC-012181.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012181.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-012181.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012181.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-06 | The totals do not match the transactions of the flow | To confirm with BUYPASS / SME | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-012181.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012181.step2.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS how a negative net amount is reported in the Totals Request. |

<details><summary>Test data - actual, step 1: TD-TC-012181.step1.return.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "082",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "020"
      },
      "AccountNumber": "341959089557347",
      "CardDiscretionaryBlockData": "270820186199498",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "121811",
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
      "SegmentLength": "0202",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "145",
      "EMVChipData": "01435F2A0208405F340101820258008406A00000002501950580000080009A032601159C01209F02060000000015009F03060000000000009F0606A000000025019F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26085E99C7F607844C7A9F2701809F3303E0F0C89F34035E03029F3501229F360213CD9F370409801DAC9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-012181.step1.return.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "082",  // I-01: recalculate: 069 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "020"
      },
      "AccountNumber": "341959089557347",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "270820186199498",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "121811",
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
      "SegmentLength": "0202",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "145",
      "EMVChipData": "01435F2A0208405F340101820258008406A00000002501950580000080009A032601159C01209F02060000000015009F03060000000000009F0606A000000025019F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26085E99C7F607844C7A9F2701809F3303E0F0C89F34035E03029F3501229F360213CD9F370409801DAC9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-012181.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "WG84AOG3",
      "SoftwareVersion": "P6FMUPC0",
      "FirmwareVersion": "G0D98RYG",
      "SequenceNumber": "121812",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "TE  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-012181.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "WG84AOG3",
      "SoftwareVersion": "P6FMUPC0",
      "FirmwareVersion": "G0D98RYG",
      "SequenceNumber": "121812",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "TE  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

## How to demonstrate the defects during the BA discussion

1. **Other negative tests that break a second rule besides the one under test** - open [TC-011628](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L16) and read the test name and objective, then open [TD-TC-011628.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011628.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber`: actual `349839402248133`; expected: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
2. **Card read from the chip or stripe, but the card data is only an MMYY expiry** - open [TC-012458](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L805) and read the test name and objective, then open [TD-TC-012458.json line 12](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012458.json#L12) → `Standard Message Data Segment → CardDiscretionaryBlockData`: actual `0330`; expected: `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.
3. **Totals Request does not match the transactions of the flow** - open [TC-011983](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L331) and read the test name and objective, then open [TD-TC-011983.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step3.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Count 00001, amount 00001500, grand total 00001500
4. **The Terminal Identifier is a generated placeholder, yet the test cases are marked ready** - open [TC-011628](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L16) and read the test name and objective, then open [TD-TC-011628.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011628.step1.purchase.json#L9), [TD-TC-011628.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011628.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821001`; expected: Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
5. **Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)** - open [TC-011983](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L331) and read the test name and objective, then open [TD-TC-011983.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber`: actual `346484592237332`; expected: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
6. **'Different terminal' negative tests use a terminal BUYPASS does not know** - open [TC-012450](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L798) and read the test name and objective, then open [TD-TC-012450.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012450.json) → `Standard Message Data Segment → TerminalIdentifier`: actual `None`; expected: Use a second real terminal of the same merchant.
7. **Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed** - open [TC-012136](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L484) and read the test name and objective, then open [TD-TC-012136.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012136.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode`: actual `6020`; expected: Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0.
8. **EMV chip data is generated, not captured from a card or simulator** - open [TC-011628](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L16) and read the test name and objective, then open [TD-TC-011628.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011628.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum`: actual `2012091700000100000102171`; expected: Confirm the checksum of the host's current CA Public Key file before execution.
9. **Expiry format for stored credentials (entry mode 10) not stated** - open [TC-011868](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L225) and read the test name and objective, then open Card Discretionary Block Data (entry mode 10 steps): actual `0430`; expected: Confirm the expiry format for entry mode 10 with BUYPASS.
10. **Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)** - open [TC-012458](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L805) and read the test name and objective, then open [TD-TC-012458.json line 11](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012458.json#L11) → `Standard Message Data Segment → AccountNumber`: actual `344702613570775`; expected: Client to supply the value; recalculate the segment length when it is filled in.
11. **Other points to confirm** - open [TC-011983](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L331) and read the test name and objective, then open TD-TC-011983.step2.completion.json: actual `(absent)`; expected: Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130.
12. **Totals Request device versions are generated placeholders** - open [TC-011983](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L331) and read the test name and objective, then open [TD-TC-011983.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step3.totals.json#L5) → `Totals Data Segment`: actual `9CGZO45C, CZEEDJ9E, 7SHM3LCM`; expected: Use the versions of the certified device that runs the test.
13. **Totals: Authorization Only (AO) bucket after the flow** - open [TC-011983](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L331) and read the test name and objective, then open [TD-TC-011983.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step3.totals.json#L5) → `Totals Data Segment`: actual `TE  `; expected: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
14. **Expected Response Code not stated for a step, or several codes accepted** - open [TC-011636](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L24) and read the test name and objective, then open test case record [test_cases.jsonl line 24](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L24) → `expected_response.response_code (step 2)`: actual `expected_response.response_code (step 2)` = `null`; expected: State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
15. **Same request as another test case (difference only on the device / response side)** - open [TC-011873](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L230) and read the test name and objective, then open TD-TC-011873.json vs TD-TC-011872.json: actual `expected 0 vs 0`; expected: Check the difference on the device / in the response; optionally use another card.
16. **Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts** - open [TC-012181](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L529) and read the test name and objective, then open [TD-TC-012181.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012181.step2.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
17. **ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context** - open [TC-012458](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L805) and read the test name and objective, then open test case record [test_cases.jsonl line 805](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl#L805) → `spec_basis[2]`: actual `spec_basis[2]` = `p.400: "Prompt Code: AN max 4"`; expected: Quote the text exactly as it appears: "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters).".

## Summary for BA

**17 defects in 14 of the 14 test cases; 5 of them are high priority.**

High priority:

- Other negative tests that break a second rule besides the one under test - 5 test case(s) (also in 27-11 (3 test cases)).
- Card read from the chip or stripe, but the card data is only an MMYY expiry - 2 test case(s) (also in 27-11 (4 test cases)).
- Totals Request does not match the transactions of the flow - 2 test case(s) (also in 27-11 (28 test cases)).
- The Terminal Identifier is a generated placeholder, yet the test cases are marked ready - 13 test case(s) (also in 27-11 (838 test cases)).
- Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) - 8 test case(s) (also in 27-11 (11 test cases)).

Medium and low priority: 'Different terminal' negative tests use a terminal BUYPASS does not know (1); Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed (1); EMV chip data is generated, not captured from a card or simulator (9); Expiry format for stored credentials (entry mode 10) not stated (3); Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (2); Other points to confirm (2); Totals Request device versions are generated placeholders (4); Totals: Authorization Only (AO) bucket after the flow (2); Expected Response Code not stated for a step, or several codes accepted (2); Same request as another test case (difference only on the device / response side) (1); Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (1); ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (4).

The risk is misleading test results and coverage, not a demonstrated host defect: the requests must match the scenario each test claims, and nothing can run before the real client values are supplied.

## ATL105 v2026-5 compendium grounding

The validator quotes the ATL105 specification text of release 2026-4 (above). Every defect kind of this sheet is also linked to the rules of the BUYPASS ATL105 v2026-5 Reference Compendium (847 rules, recorded in `knowledge_base/atl105_knowledge.db`). **Basis** = the compendium rule states the requirement the defect checks; **related** = rules to read with the finding; **outside the compendium** = the requirement is in a chapter the compendium does not cover, so the 2026-4 text quoted above is the only basis. Each rule id below was checked against the knowledge base when this sheet was written.

| Defect id | Defect | Test cases in the run | Compendium basis (v2026-5) | Related rules | Outside the compendium |
|---|---|---:|---|---|---|
| D-09 | A negative test breaks more than the one rule it is meant to break | 270 | - | VARINFO-RULE-044, ELEM-A-RULE-112, CODE-RULE-033, ELEM-A-RULE-016 | - |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | 5 | ELEM-A-RULE-010, ELEM-A-RULE-036 | VARINFO-RULE-013, ELEM-A-RULE-012 | - |
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | 28 | CODE-RULE-052, CODE-RULE-053, SEG-RULE-058, SEG-RULE-059 | SEG-RULE-057 | - |
| C-03 | Test case marked 'ready' although its Terminal Identifier is a placeholder | 1 | - | ELEM-A-RULE-111, ELEM-A-RULE-112, SEG-RULE-008 | - |
| I-01 | Terminal Identifier is a generated placeholder | 809 | - | ELEM-A-RULE-111, ELEM-A-RULE-112, SEG-RULE-008 | - |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | 538 | - | SEG-RULE-007, SEG-RULE-012, VARINFO-RULE-013, VARINFO-RULE-044, VARINFO-RULE-098, VARINFO-RULE-059, SEG-RULE-116 | - |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | 51 | - | ELEM-A-RULE-112, CODE-RULE-033, VARINFO-RULE-084 | - |
| S-05 | Other points to confirm | 86 | - | - | - |
| I-04 | EMV chip data is generated, not from a card / simulator | 241 | - | SEG-RULE-116, ELEM-B-RULE-083 | - |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | 291 | - | ELEM-A-RULE-090, ELEM-A-RULE-091, ELEM-A-RULE-092 | - |
| I-05 | Totals Request device versions are generated placeholders | 74 | - | SEG-RULE-055, SEG-RULE-056 | - |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | 101 | - | SEG-RULE-073, SEG-RULE-002 | - |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | 97 | - | CODE-RULE-024, VARINFO-RULE-060, ELEM-A-RULE-036, ELEM-A-RULE-016 | - |
| C-08 | Same request as another test case (difference only on the device / response side) | 1 | - | - | - |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | 10 | - | CODE-RULE-053, SEG-RULE-058 | - |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | 8 | - | CODE-RULE-052 | - |
| Q-03 | Quote is not word-for-word | 37 | - | - | - |
| Q-04 | Citation or device checkpoint from an unrelated section or document | 51 | - | - | - |

Basis rules, word for word from the compendium:

- **ELEM-A-RULE-010** (compendium p.79; spec p13-24, p13-31): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31"
- **ELEM-A-RULE-036** (compendium p.80; spec p13-32): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32"
- **CODE-RULE-052** (compendium p.292; spec p9-8): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8"
- **CODE-RULE-053** (compendium p.292; spec p9-8): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8"
- **SEG-RULE-058** (compendium p.39; spec p12-20): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)"
- **SEG-RULE-059** (compendium p.39; spec p12-20): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)"

### v2026-5 rule changes that touch this run

Segments sent by the run's requests: 100 (1,329), 102 (206), 105 (74), 111 (1,330), 130 (248). Appendix I tables sent in Segment 111: 003 (14), 004 (2), 005 (1,330), 006 (8), 007 (44), 009 (8), 013 (2), 014 (8), 018 (8), 028 (7), 029 (7), 030 (420), 031 (1,330), 032 (173), 040 (12), 041 (8), 042 (8), 044 (2), 049 (165), 055 (8), 060 (8), 082 (10).

14 rule(s) of these segments / tables are new or updated in v2026-5 - the AI review checks each one against the test data ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part A):

- **CODE-RULE-063** (compendium p.293; spec pAF-1, pI-88) [new in v2026-5]: "Incremental Auth (App AF): Seg 111 Table 082 Incremental Auth Data (Terminal Transaction Number, unique per terminal for each open IA) should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063). (new v2026-5) pAF-1, pI-88" - about segment 111
- **ELEM-B-RULE-140** (compendium p.215; spec p13-159) [new in v2026-5]: "Non-Fuel products in DS 102 (especially MasterCard Enhanced Fleet EMV) 243 identifies the Non-Fuel product measurement code; repeated for up to 10 Non-Fuel products; carried in Variable Information Data Segment (DS 111) Table ID 78, sub-table ID 14 (new v2026-5) p13-159" - about segment 111
- **VARINFO-RULE-188** (compendium p.262; spec pI-81) [new in v2026-5]: "Table 078 → total ≤999; every product code in 078 also present in Product Code Data Segment 102; applicable taxes already included in Standard Segment Transaction Amount (new v2026-5) pI-81" - about segment 102
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [new in v2026-5]: "Table 032 sub-table 11 → Reserved; not interpreted as Online Refund/Refund Authorization Indicator (new v2026-5) pI-27" - about info table I-032
- **VARINFO-RULE-195** (compendium p.263; spec pI-87–pI-88) [new in v2026-5]: "Discover Original/Estimated Auth and all subsequent txns (Incremental Auths, partial/full reversals, IA completions) → Table 082 Terminal Transaction Number (length 004) mandatory (new v2026-5) pI-87–pI-88" - about info table I-082
- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [new in v2026-5]: "Table 082 → TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes (new v2026-5) pI-88" - about info table I-082
- **VARINFO-RULE-197** (compendium p.263; spec pI-88) [new in v2026-5]: "Visa/MasterCard/Amex → Table 082 optional (highly encouraged with Table 063); absence not an error (new v2026-5) pI-88" - about info table I-082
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
Run key `american_express_credit:main:20261130-165657-f86893` - 34 result(s) recorded by the AI / SME review between 2026-11-30T18:09 and 2026-11-30T18:23: NEEDS_SME 15 · REJECTED 10 · COMPLIANT 6 · CONFIRMED 3. Every rule id and quote was checked against the ATL105 v2026-5 compendium when it was recorded (`add-finding` refuses anything else); corrected results are replaced by their correction.

| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | Rationale | By |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `03d28582` | **COMPLIANT** | TC-011613 | NONE | Segment 111 -> Table 082 | `Table 082 (absent)` | Table 082 on Incremental Authorization transaction types | CODE-RULE-063 | high | Worklist main A1: Opened TD-TC-011613.json and its sidecar. The test case is a Purchase/Capture approved (BR1_TS1_TC3), not an Incremental Authorization series, so the rule's Table 082 expectation does not apply to this request. | copilot |
| 2 | `33e3712f` | **COMPLIANT** | TC-011613 | NONE | Segments 102/111 -> non-fuel product measurement | `No Segment 102 or Table 078` | Apply when non-fuel product data is carried | ELEM-B-RULE-140 | high | Worklist main A2: Opened TD-TC-011613.json and its sidecar. The request has no product-code segment or Table 078; compliance is limited to the absence of this conditional payload - no fleet product payload was validated. | copilot |
| 3 | `78db9212` | **COMPLIANT** | TC-012340 | NONE | Segment 111 -> Table 078 | `(absent); ProductCode=400` | Table 078 constraints apply when Table 078 is sent | VARINFO-RULE-188 | high | Worklist main A3: Opened TD-TC-012340.json and its sidecar; tables sent: 005, 031, 030, not 078. The rule constrains Table 078 when it is sent and does not require inventing it for this request. | copilot |
| 4 | `64437c84` | **COMPLIANT** | TC-011632 | NONE | Segment 111 -> Table 032 | `08001I` | Do not send or interpret sub-table 11 as a refund authorization indicator | VARINFO-RULE-167 | high | Worklist main A4: Opened TD-TC-011632.json and its sidecar; Table 032 carries sub-table(s) 08, not the reserved sub-table 11. | copilot |
| 5 | `0dafecba` | **COMPLIANT** | TC-011634 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 1610` | Table 082 with a 4-character Terminal Transaction Number | VARINFO-RULE-195 | high | Worklist main A5: Opened TD-TC-011634.json and its sidecar. The 'Decision table: Purchase/Capture with incremental = original' (BR1_TS1_TC24) request sends Table 082 with length 004 (1610, an awaited client value). The mandate is for Discover only; the American Express Credit request carries the tab | copilot |
| 6 | `dcdb606a` | **NEEDS_SME** | TC-011634 | NONE | Segment 111 -> Table 082 | `1610; awaiting_client_value` | Unique TTN per open original IA; retained across its series | VARINFO-RULE-196 | medium | Worklist main A6: Opened TD-TC-011634.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. | copilot |
| 7 | `589003fa` | **COMPLIANT** | TC-011634 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 1610` | Optional for American Express Credit; presence or absence alone is not a defect | VARINFO-RULE-197 | high | Worklist main A7: Opened TD-TC-011634.json and its sidecar. This verdict checks the optionality of Table 082 for American Express Credit only, not the execution-time uniqueness of an awaited transaction number. | copilot |
| 8 | `28c461d7` | **NEEDS_SME** | TC-011854 | NONE | Request I-049/18; response K-034 | `I-049=021C; gating sub-table 18 absent; no captured response` | Check a returned Table 034 against its request gate | ADDINFO-RULE-046 | medium | Worklist main A8: Opened TD-TC-011854.json and its sidecar. The request lacks Table 049 sub-table 18, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 9 | `daa1ff12` | **NEEDS_SME** | TC-011854 | NONE | Request I-049/22; response K-038 | `I-049=021C; gating sub-table 22 absent; no captured response` | Check a returned Table 038 against its request gate | ADDINFO-RULE-051 | medium | Worklist main A9: Opened TD-TC-011854.json and its sidecar. The request lacks Table 049 sub-table 22, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 10 | `454be6a7` | **NEEDS_SME** | TC-011854 | NONE | Request I-049/26; response K-039 | `I-049=021C; gating sub-table 26 absent; no captured response` | Check a returned Table 039 against its request gate | ADDINFO-RULE-058 | medium | Worklist main A10: Opened TD-TC-011854.json and its sidecar. The request lacks Table 049 sub-table 26, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 11 | `7d8a333e` | **NEEDS_SME** | TC-011854 | NONE | Request I-049/25; response K-044 | `I-049=021C; gating sub-table 25 absent; no captured response` | Check a returned Table 044 against its request gate | ADDINFO-RULE-060 | medium | Worklist main A11: Opened TD-TC-011854.json and its sidecar. The request lacks Table 049 sub-table 25, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 12 | `c925beee` | **NEEDS_SME** | TC-011854 | NONE | Request I-049/27; response K-045 | `I-049=021C; gating sub-table 27 absent; no captured response` | Check a returned Table 045 against its request gate | ADDINFO-RULE-061 | medium | Worklist main A12: Opened TD-TC-011854.json and its sidecar. The request lacks Table 049 sub-table 27, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 13 | `3b8614a3` | **NEEDS_SME** | TC-011854 | NONE | Request I-049/28; response K-046 | `I-049=021C; gating sub-table 28 absent; no captured response` | Check a returned Table 046 against its request gate | ADDINFO-RULE-062 | medium | Worklist main A13: Opened TD-TC-011854.json and its sidecar. The request lacks Table 049 sub-table 28, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 14 | `d49967e8` | **NEEDS_SME** | TC-011854 | NONE | Request I-049/30; response K-047 | `I-049=021C; gating sub-table 30 absent; no captured response` | Check a returned Table 047 against its request gate | ADDINFO-RULE-063 | medium | Worklist main A14: Opened TD-TC-011854.json and its sidecar. The request lacks Table 049 sub-table 30, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 15 | `b570a9d5` | **REJECTED** | TC-011628 | D-09 (FIELD_2) | Segment 100 -> AccountNumber | `349839402248133 (BIN 349839, 15 digits, check digit valid)` | A 15-digit American Express Credit account number with a valid check digit; the MasterCard range does not apply | ELEM-A-RULE-003 | high | Worklist main C1: Opened TD-TC-011628.step1.purchase.json line 14. The validator applies the MasterCard range 51-55 / 2221-2720 to every card, but this is a test of American Express Credit; the ATL105 Account Number format is variable up to 24 bytes and the value passes the check-digit test, so the  | copilot |
| 16 | `d909ca03` | **NEEDS_SME** | TC-012458 | D-13 (FIELD_12) | Step 1 Segment 100 -> CardDiscretionaryBlockData | `0330; Table 005=051` | Resolve the card-data layout against the actual source card data | ELEM-A-RULE-010 | medium | Worklist main C2: Opened TD-TC-012458.json (line 12) and the sidecar. The request is a contact chip test (Table 005 = 051, a negative test: Required field Prompt Code omitted). The basis rules describe Track 2 parsing of a swipe and the keyed expiry; they do not directly define this card-data conten | copilot |
| 17 | `52a59c1f` | **CONFIRMED** | TC-011983 | D-01 (TOTALS_FLOW_MISMATCH) | Step 3 Segment 105 -> totals | `TE count 00001, amount 00000000, grand total 00000000` | count 00001, amount 00001500, grand total 00001500 for this flow | CODE-RULE-052 | high | Worklist main C3: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, bu | copilot |
| 18 | `7a797a5a` | **REJECTED** | TC-012453 | C-03 (READY_WITH_PLACEHOLDER) | Test case status vs Segment 100 -> TerminalIdentifier | `status ready; TerminalIdentifier AAAAAAAAAAAAAAAAAAAAAAA` | No change: the terminal is an environment value or the deliberate violation of the test | - | high | Worklist main C4: Opened the definition, TD-TC-012453.json and the sidecar. The negative objective is 'Terminal Identifier one byte over its documented maximum length (22)': the Terminal Identifier 'AAAAAAAAAAAAAAAAAAAAAAA' is the intentionally malformed value under test, not a generated valid termi | copilot |
| 19 | `284d7007` | **REJECTED** | TC-011613 | D-11 (FIELD_2) | Segment 100 -> AccountNumber | `348632195076683 (BIN 348632, 15 digits, check digit valid)` | A 15-digit American Express Credit account number with a valid check digit; the MasterCard range does not apply | ELEM-A-RULE-003 | high | Worklist main C5: Opened TD-TC-011613.json line 14. The validator applies the MasterCard range 51-55 / 2221-2720 to every card, but this is a test of American Express Credit; the ATL105 Account Number format is variable up to 24 bytes and the value passes the check-digit test, so the MasterCard-rang | copilot |
| 20 | `c9a2668a` | **REJECTED** | TC-012450 | C-07 (X_NEG_RANDOM_TERMINAL) | Segment 100 -> TerminalIdentifier | `Segment 100 omitted; no TerminalIdentifier` | Do not infer a different generated terminal from an omitted segment | - | high | Worklist main C6: Opened TD-TC-012450.json. The negative objective (required segment 100 Standard Message Data Segment omitted) omits Segment 100; the finding's empty value comes from that design, not from an unregistered terminal. The recorded C-07 filter also treats the generated terminal as an en | copilot |
| 21 | `72f2557b` | **NEEDS_SME** | TC-012136 | S-05 (X_MOTO_COMPLETION_CODE) | Step 2 Segment 100 -> PromptCode | `6020` | BUYPASS-confirmed Mail/Phone completion Transaction Type | - | medium | Worklist main C7: Opened both Mail/Phone requests and sidecars. The completion step sends Transaction Type 6; the worklist names the completion-code choice as unresolved and no compendium rule read here decides it, so no other code is substituted. Files opened: TD-TC-012136.step1.moto-auth-only.json | copilot |
| 22 | `f78d9afc` | **NEEDS_SME** | TC-011636 | C-04 (EXPECTED_RESPONSE_OPEN) | Expected Response Code | `any of 0, 2` | An operation-specific Response Code oracle | - | medium | Worklist main C8: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-011636.step1.purchase. | copilot |
| 23 | `2148dd3b` | **NEEDS_SME** | TC-011983 | S-05 (EMV_COMPLETION_NO_CHIP_DATA) | Step 2 -> Segment 130 | `(absent)` | BUYPASS-confirmed chip-data requirements for this EMV completion | - | medium | Worklist main C9: Opened the original EMV request, the completion and their sidecars. The completion carries no chip-data segment; the worklist supplies no compendium basis that decides this completion-specific requirement. Files opened: TD-TC-011983.step1.auth-only.json, TD-TC-011983.step2.completi | copilot |
| 24 | `25a82243` | **NEEDS_SME** | TC-011854 | S-01 (COF_EXPIRY_FORMAT) | Segment 100 -> CardDiscretionaryBlockData | `0329` | Clarify the expiry format for stored credentials | ELEM-A-RULE-036 | medium | Worklist main C10: Opened TD-TC-011854.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. | copilot |
| 25 | `efaacd37` | **REJECTED** | TC-011873 | C-08 (X_SAME_REQUEST) | Segment 111 -> Table 004 (TC-011873 vs TC-011872) | `identical stand-in 2697; expected 0 vs 0` | No test-data change: the client supplies the matching / differing codes | - | medium | Worklist main C11: Opened both definitions ('with cvv2 = true → approved' and 'with cvv2 = mismatch → approved (to confirm)'), both requests and sidecars. The requests share the same awaited stand-in for Table 004, and the sidecars declare that the client supplies the card's real code and, for the m | copilot |
| 26 | `e94bd05d` | **NEEDS_SME** | TC-011983 | S-02 (TOTALS_AO_BUCKET) | Segment 105 -> AO bucket | `TE  ` | Clarify the AO bucket treatment after the flow | CODE-RULE-053 | medium | Worklist main C12: Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-011983.step1.au | copilot |
| 27 | `2f7aea40` | **NEEDS_SME** | TC-012181 | S-06 (TOTALS_NEGATIVE_NET) | Segment 105 -> totals | `count 00001, amount 00000000, grand total 00000000` | BUYPASS-confirmed encoding of a negative amount after the return | CODE-RULE-052 | medium | Worklist main C13: Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-012181.step1.return.json, TD-TC-012181.step2.totals.json. | copilot |
| 28 | `f1a3829f` | **CONFIRMED** | TC-011654 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `340553249610608` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E1: Opened TD-TC-011654.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected. | copilot |
| 29 | `bf2ef3bb` | **REJECTED** | TC-011654 | D-09 (FIELD_2) | Segment 100 -> AccountNumber | `340553249610608 (BIN 340553, 15 digits, check digit valid)` | A 15-digit American Express Credit account number with a valid check digit; the MasterCard range does not apply | ELEM-A-RULE-003 | high | Worklist main E2: Opened TD-TC-011654.json line 14 and its sidecar (Account Number declared as an awaited client value). The validator applies the MasterCard range 51-55 / 2221-2720 to every card, but this is a test of American Express Credit; the ATL105 Account Number format is variable up to 24 by | copilot |
| 30 | `1daf1bec` | **CONFIRMED** | TC-011648 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> EncryptedPINBlockData | `310888ECDE6B092814EEC92F4984F95ABCBB` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E3: Opened TD-TC-011648.json (line 16) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected. | copilot |
| 31 | `d90e3162` | **REJECTED** | TC-012147 | D-11 (FIELD_2) | Segment 100 -> AccountNumber | `341087693631686 (BIN 341087, 15 digits, check digit valid)` | A 15-digit American Express Credit account number with a valid check digit; the MasterCard range does not apply | ELEM-A-RULE-003 | high | Worklist main E4: Opened TD-TC-012147.json line 14 and its sidecar (Account Number declared as an awaited client value). The validator applies the MasterCard range 51-55 / 2221-2720 to every card, but this is a test of American Express Credit; the ATL105 Account Number format is variable up to 24 by | copilot |
| 32 | `4f8e5cd6` | **REJECTED** | TC-011868 | D-09 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a American Express Credit card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P3 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-011868.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the  | copilot |
| 33 | `5693a255` | **REJECTED** | TC-011854 | D-11 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a American Express Credit card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P6 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-011854.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/ | copilot |
| 34 | `c6773a91` | **REJECTED** | TC-011647 | D-11 (FIELD_105_13) | Step 2 Segment 105 -> CardLabel | `'TE'` | 'TE' (Section 9.2 category of this flow), as sent | - | high | Additional review of easy-read card P7 (FIELD_105_13, not in the worklist): opened TD-TC-011647.step1.purchase.json, TD-TC-011647.step2.totals.json. The totals request (line 20) uses the 'TE' category and American Express transactions, which Section 9.2 groups under 'TE'. The validator expects the C | copilot |

Quoted compendium text (word for word, with the source it was verified in):

- **CODE-RULE-063** (compendium p.293; spec pAF-1, pI-88) [result 1]: "should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063)"
- **ELEM-B-RULE-140** (compendium p.215; spec p13-159) [result 2]: "carried in Variable Information Data Segment (DS 111) Table ID 78, sub-table ID 14"
- **VARINFO-RULE-188** (compendium p.262; spec pI-81) [result 3]: "every product code in 078 also present in Product Code Data Segment 102"
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [result 4]: "Table 032 sub-table 11 → Reserved"
- **VARINFO-RULE-195** (compendium p.263; spec pI-87–pI-88) [result 5]: "Table 082 Terminal Transaction Number (length 004) mandatory"
- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [result 6]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes"
- **VARINFO-RULE-197** (compendium p.263; spec pI-88) [result 7]: "Table 082 optional (highly encouraged with Table 063); absence not an error"
- **ADDINFO-RULE-046** (compendium p.264; spec pK-26) [result 8]: "I-049/18 = 0/1 or absent → not returned"
- **ADDINFO-RULE-051** (compendium p.264; spec pK-31) [result 9]: "MasterCard/Maestro + I-049/22 = Y → Table 038 Transaction Link ID (ans, 22, special characters allowed); otherwise absent"
- **ADDINFO-RULE-058** (compendium p.265; spec pK-30–pK-31) [result 10]: "Table 039 returned only when request had I-049/26"
- **ADDINFO-RULE-060** (compendium p.265; spec pK-33) [result 11]: "Table 044 Merchant Tran ID echoed only if I-049/25 = Y"
- **ADDINFO-RULE-061** (compendium p.265; spec pK-33) [result 12]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y"
- **ADDINFO-RULE-062** (compendium p.265; spec pK-33) [result 13]: "Table 046 Voyager Restriction Code (length 001, N1) returned only if I-049/28 = Y"
- **ADDINFO-RULE-063** (compendium p.265; spec pK-33–pK-34) [result 14]: "Table 047 Visa Category Code returned only for card type Visa with I-049/30 in request"
- **ELEM-A-RULE-003** (compendium p.79; spec p13-23/24) [result 15]: "variable, ≤24 bytes"
- **ELEM-A-RULE-010** (compendium p.79; spec p13-24, p13-31) [result 16]: "Track 2 swipe → data between sentinels split at ="
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 17]: "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount"
- **ELEM-A-RULE-003** (compendium p.79; spec p13-23/24) [result 19]: "variable, ≤24 bytes"
- **ELEM-A-RULE-036** (compendium p.80; spec p13-32) [result 24]: "Manually keyed card → expiration date MMYY in No. 12"
- **CODE-RULE-053** (compendium p.292; spec p9-8) [result 26]: "Grand total excludes AO, SV1, SV3, SV4, HD"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 27]: "Merchandise Return +count/−amount"
- **ELEM-A-RULE-003** (compendium p.79; spec p13-23/24) [result 29]: "variable, ≤24 bytes"
- **ELEM-A-RULE-003** (compendium p.79; spec p13-23/24) [result 31]: "variable, ≤24 bytes"
- **ATL105 2026-3, PDF p.142** [result 32]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type"
- **ATL105 2026-3, PDF p.142** [result 33]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type"
- **ATL105 2026-3, PDF p.69** [result 34]: "TE American Express"
<!-- ATL105-KB:AI-REVIEW:END -->

<a id="appendix"></a>

## Appendix - run files checked, documents and how this sheet was produced

The run's `MANIFEST.json` lists 2,880 files with their SHA-256; 2,880 of them are in the folder. Files these test cases use:

| File | SHA-256 | Same as MANIFEST.json |
|---|---|---|
| [test_cases/test_cases.jsonl](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_cases/test_cases.jsonl) | `1b0405e9ddfc994b…` | yes |
| [test_data/TD-TC-011628.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011628.step1.purchase.json) | `765f3cd53a7b35a5…` | yes |
| [test_data/TD-TC-011628.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011628.step2.reversal.json) | `4cccbb8cfa9863ea…` | yes |
| [test_data/TD-TC-011868.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011868.step1.purchase.json) | `506d70d64dd5b320…` | yes |
| [test_data/TD-TC-011868.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011868.step2.reversal.json) | `9ba8bd15d36ef4f3…` | yes |
| [test_data/TD-TC-012458.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012458.json) | `160e7dd4db91fc34…` | yes |
| [test_data/TD-TC-012459.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012459.json) | `06349256aaa069bb…` | yes |
| [test_data/TD-TC-011983.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step1.auth-only.json) | `62c967cb0f7d6d66…` | yes |
| [test_data/TD-TC-011983.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step2.completion.json) | `957d11be357f9450…` | yes |
| [test_data/TD-TC-011983.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011983.step3.totals.json) | `92b77854720b82c5…` | yes |
| [test_data/TD-TC-012006.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step1.auth-only.json) | `afde8973de737421…` | yes |
| [test_data/TD-TC-012006.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step2.completion.json) | `1f2f15fd1c44737b…` | yes |
| [test_data/TD-TC-012006.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012006.step3.totals.json) | `842269fba3d6ebbd…` | yes |
| [test_data/TD-TC-011613.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011613.json) | `844b0815056ba1e9…` | yes |
| [test_data/TD-TC-011647.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011647.step1.purchase.json) | `94c745e04fb72a9e…` | yes |
| [test_data/TD-TC-011647.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011647.step2.totals.json) | `9f3e41e45460aa3d…` | yes |
| [test_data/TD-TC-011854.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011854.json) | `1a32f81a6f751c22…` | yes |
| [test_data/TD-TC-012450.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012450.json) | `ebe1700c37ecf4e0…` | yes |
| [test_data/TD-TC-012136.step1.moto-auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012136.step1.moto-auth-only.json) | `7487d2aa494df042…` | yes |
| [test_data/TD-TC-012136.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012136.step2.completion.json) | `906cf96310a94a79…` | yes |
| [test_data/TD-TC-011636.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011636.step1.purchase.json) | `9369a063fb4a5339…` | yes |
| [test_data/TD-TC-011636.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011636.step2.reversal.json) | `bf13a096d03783ed…` | yes |
| [test_data/TD-TC-011873.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-011873.json) | `9f89d6edc74b768e…` | yes |
| [test_data/TD-TC-012181.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012181.step1.return.json) | `f3e807f562265ae6…` | yes |
| [test_data/TD-TC-012181.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/american_express_credit/test_data/TD-TC-012181.step2.totals.json) | `3f41ceecb5d8b896…` | yes |

The other 1,380 test data files of the run were read as well, for the checks across test cases (Sequence Number per terminal, identical requests).

| Document | What it is |
|---|---|
| [Result_MD_Folder/ATL105-TD-Validation-Summary.md](Result_MD_Folder/ATL105-TD-Validation-Summary.md) | Summary: every finding with the ATL105 section, PDF page, printed page and exact text, how to check it by hand and the fix |
| [Result_MD_Folder/TC-011628.md](Result_MD_Folder/TC-011628.md) | BR1_TS1_TC18: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-011868.md](Result_MD_Folder/TC-011868.md) | BR1_TS7_TC10: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-012458.md](Result_MD_Folder/TC-012458.md) | BR1_TS147_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-012459.md](Result_MD_Folder/TC-012459.md) | BR1_TS173_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-011983.md](Result_MD_Folder/TC-011983.md) | BR1_TS11_TC20: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-012006.md](Result_MD_Folder/TC-012006.md) | BR1_TS12_TC20: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-011613.md](Result_MD_Folder/TC-011613.md) | BR1_TS1_TC3: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-011647.md](Result_MD_Folder/TC-011647.md) | BR1_TS1_TC37: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-011854.md](Result_MD_Folder/TC-011854.md) | BR1_TS7_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-012450.md](Result_MD_Folder/TC-012450.md) | BR1_TS21_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-012136.md](Result_MD_Folder/TC-012136.md) | BR1_TS19_TC4: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-011636.md](Result_MD_Folder/TC-011636.md) | BR1_TS1_TC26: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-011873.md](Result_MD_Folder/TC-011873.md) | BR1_TS7_TC15: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-012181.md](Result_MD_Folder/TC-012181.md) | BR1_TS21_TC8: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Manual Validation/TC-011628-Manual-Validation.md](Manual%20Validation/TC-011628-Manual-Validation.md) | BR1_TS1_TC18: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-011868-Manual-Validation.md](Manual%20Validation/TC-011868-Manual-Validation.md) | BR1_TS7_TC10: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-012458-Manual-Validation.md](Manual%20Validation/TC-012458-Manual-Validation.md) | BR1_TS147_TC1: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-012459-Manual-Validation.md](Manual%20Validation/TC-012459-Manual-Validation.md) | BR1_TS173_TC1: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-011613-Manual-Validation.md](Manual%20Validation/TC-011613-Manual-Validation.md) | BR1_TS1_TC3: step-by-step manual validation guide with the ATL105 extracts |

Produced with (from `core-auth-ai-validation-framework/regression-artifact-validator`): `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\american_express_credit --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\american_express_credit" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc`. The validator ran on all 811 test cases of the run; this sheet covers the test cases above.

