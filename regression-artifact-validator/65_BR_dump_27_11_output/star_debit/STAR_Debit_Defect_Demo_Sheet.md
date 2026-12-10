# STAR Debit run 65BR-27-11: defect demo sheet for the BA review

> <!-- ATL105-KB:EASY-READ --> **Easier to read:** [STAR_Debit_Defect_Sheet_Easy_Read.md](STAR_Debit_Defect_Sheet_Easy_Read.md) lists only the defects, each with one example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 2026-3 PDF page to check it by hand. This sheet keeps the full technical detail.

## Purpose and scope

This sheet validates the AI-generated run `star_debit` (main run, 447 test cases) with the ATL105 validator and the ATL105 v2026-5 knowledge base. It shows what changed since the previous recorded run, every defect the validator finds with all affected test cases, and the actual and expected test data of representative test cases. Every finding was produced by the ATL105 validator from the test case definitions and their test data files, every ATL105 text quoted here was found word for word on its PDF page, and every compendium rule cited was checked against the knowledge base.

| Item | Value |
|---|---|
| Run | [star_debit](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/) - MasterCard Credit run of 27 Nov 2026, build `atl105-full-generated-1f7559092f` (only this run was used; its files were checked against the run's own MANIFEST.json - see the appendix) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf` |
| Test cases | [TC-015590](#tc-015590), [TC-015775](#tc-015775), [TC-016067](#tc-016067), [TC-016069](#tc-016069), [TC-015850](#tc-015850), [TC-015871](#tc-015871), [TC-015616](#tc-015616), [TC-015574](#tc-015574), [TC-015605](#tc-015605), [TC-015761](#tc-015761), [TC-016074](#tc-016074), [TC-015951](#tc-015951) |
| AI result | FAIL 11 · REVIEW 1 |
| Readiness | 7 `needs_client_input`, 4 `requires_review`, 1 `ready` |

- **TC** = test case: what the test says it will exercise (`test_cases.jsonl`, one test case per line).
- **TD** = test data: the request prepared for transmission to the host (`test_data/TD-TC-....json`).
- **DS** = data segment (Segment 100, 111, ...); **on the wire** = actually included in the transmitted request.
- **Element** = ATL105 data element (Chapter 13); **Table** = Variable Information table in Segment 111 (Appendix I).
- **FAIL** = must be fixed; **BLOCKED** = cannot run until a client or run-time value is supplied; **REVIEW** = to correct or to confirm with BUYPASS.

These are composition defects in the delivered test cases and test data, found by reading them against ATL105 - not observed production failures. No host transactions were executed for this review.

## What changed since the 27-11 run

The same validator (same ATL105 rules) was run on the 27-11 run (`mastercard_Credit_27_11_24`, 839 test cases, 1,440 test data files: FAIL 34 · BLOCKED 804 · REVIEW 1) and on this run (447 test cases, 767 test data files: FAIL 446 · REVIEW 1), so the counts below can be compared. Both runs are recorded in the ATL105 knowledge base (run keys `mastercard_Credit_27_11_24:main:20261127-171107-62a3bc` and `star_debit:main:20261130-171110-313cc6`). A regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.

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

| Id | Defect | Kind | 27-11 (839 TCs) | this run (447 TCs) | Change |
|---|---|---|---:|---:|---|
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | Test data defect | 28 | 18 | fewer |
| D-09 | A negative test breaks more than the one rule it is meant to break | Test data defect | 3 | 127 | more |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | Test data defect | 11 | 319 | more |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | Test data defect | 4 | 0 | **fixed** |
| C-02 | Negative test premise contradicts ATL105 (the rule it claims to break does not exist) | Test case defect | 0 | 1 | **new** |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | Test case issue to correct | 299 | 153 | fewer |
| Q-02 | Quote is on a different page than cited | Citation issue | 1 | 0 | **fixed** |
| Q-03 | Quote is not word-for-word | Citation issue | 44 | 36 | fewer |
| Q-04 | Citation or device checkpoint from an unrelated section or document | Citation issue | 51 | 1 | fewer |
| I-01 | Terminal Identifier is a generated placeholder | Awaiting client input / run-time value | 838 | 444 | fewer |
| I-04 | EMV chip data is generated, not from a card / simulator | Awaiting client input / run-time value | 243 | 170 | fewer |
| I-05 | Totals Request device versions are generated placeholders | Awaiting client input / run-time value | 74 | 50 | fewer |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | Awaiting client input / run-time value | 102 | 446 | more |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | To confirm with BUYPASS / SME | 49 | 35 | fewer |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | To confirm with BUYPASS / SME | 95 | 36 | fewer |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | To confirm with BUYPASS / SME | 10 | 6 | fewer |
| S-05 | Other points to confirm | To confirm with BUYPASS / SME | 86 | 23 | fewer |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | To confirm with BUYPASS / SME | 8 | 6 | fewer |

New in this run: **C-02**. Gone: D-13, Q-02.

### Declared stand-in values

This run declares its run-time links and client values in `test_data_meta/<file>.meta.json` (`valueSubstitutions`), as its DELIVERY_CONTRACT.md describes: the test data carries a format-valid stand-in and the sidecar names what replaces it. 1,871 findings of checks that only compare the declared stand-in with the test case's placeholder (or with the original step) are reported as I-11 (run-time link) or I-12 (client value) - awaiting values, not defects (decision recorded in the knowledge base); each keeps the validator's own text. The AI review checks one example of each kind ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part E).

| Validator finding | Rule | Declared as | Reported as | Findings |
|---|---|---|---|---:|
| D-06 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 1,229 |
| D-09 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 642 |

## Defects in this sheet

**In the run** = test cases of the whole run (447) with the defect; **shown** = test cases of this sheet. Each defect section lists every affected test case of the run.

| Defect | In the run | Shown | Kind | Defect id | Priority |
|---|---:|---:|---|---|---|
| [1. Other negative tests that break a second rule besides the one under test](#d1) | 127 | 5 | Test data defect | D-09 (also in 27-11 (3 test cases)) | High |
| [2. Totals Request does not match the transactions of the flow](#d2) | 18 | 2 | Test data defect | D-01 (also in 27-11 (28 test cases)) | High |
| [3. Negative tests whose premise is not in ATL105 - the expected decline is not justified](#d3) | 1 | 1 | Test case defect | C-02 (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11)) | High |
| [4. The Terminal Identifier is a generated placeholder, yet the test cases are marked ready](#d4) | 444 | 11 | Awaiting client input / run-time value | I-01 (also in 27-11 (838 test cases)) | High |
| [5. Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)](#d5) | 319 | 6 | Test data defect | D-11 (also in 27-11 (11 test cases)) | High |
| [6. 'Different terminal' negative tests use a terminal BUYPASS does not know](#d6) | 35 | 1 | To confirm with BUYPASS / SME | C-07 (also in 27-11 (49 test cases)) | Medium |
| [7. EMV chip data is generated, not captured from a card or simulator](#d7) | 170 | 6 | Awaiting client input / run-time value | I-04 (also in 27-11 (243 test cases)) | Medium |
| [8. Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)](#d8) | 446 | 11 | Awaiting client input / run-time value | I-12 (also in 27-11 (102 test cases)) | Medium |
| [9. Expiry format for stored credentials (entry mode 10) not stated](#d9) | 36 | 3 | To confirm with BUYPASS / SME | S-01 (also in 27-11 (95 test cases)) | Medium |
| [10. Other points to confirm](#d10) | 23 | 2 | To confirm with BUYPASS / SME | S-05 (also in 27-11 (76 test cases)) | Medium |
| [11. Totals Request device versions are generated placeholders](#d11) | 50 | 4 | Awaiting client input / run-time value | I-05 (also in 27-11 (74 test cases)) | Medium |
| [12. Totals: Authorization Only (AO) bucket after the flow](#d12) | 6 | 2 | To confirm with BUYPASS / SME | S-02 (also in 27-11 (10 test cases)) | Medium |
| [13. Expected Response Code not stated for a step, or several codes accepted](#d13) | 153 | 2 | Test case issue to correct | C-04 (also in 27-11 (299 test cases)) | Medium |
| [14. Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts](#d14) | 6 | 1 | To confirm with BUYPASS / SME | S-06 (also in 27-11 (8 test cases)) | Medium |
| [15. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#d15) | 37 | 3 | Citation issue | Q-03 (also in 27-11 (95 test cases)) | Low |

<a id="d1"></a>

## Defect 1: Other negative tests that break a second rule besides the one under test

**Priority:** High · **Kind:** Test data defect · **Test cases:** 5 shown (127 in the run) · **Defect id:** D-09 (also in 27-11 (3 test cases))

<details><summary>All 127 test cases of the run with this defect (click to expand)</summary>

[TC-015590](#tc-015590), [TC-015591](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L18), [TC-015592](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L19), [TC-015593](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L20), [TC-015594](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L21), [TC-015599](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L26), [TC-015600](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L27), [TC-015616](#tc-015616), [TC-015633](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L59), [TC-015634](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L60), [TC-015635](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L61), [TC-015636](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L62), [TC-015637](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L63), [TC-015643](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L69), [TC-015644](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L70), [TC-015670](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L91), [TC-015671](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L92), [TC-015672](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L93), [TC-015673](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L94), [TC-015674](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L95), [TC-015679](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L100), [TC-015680](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L101), [TC-015705](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L119), [TC-015706](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L120), [TC-015707](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L121), [TC-015708](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L122), [TC-015709](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L123), [TC-015714](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L128), [TC-015715](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L129), [TC-015740](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L147), [TC-015741](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L148), [TC-015742](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L149), [TC-015743](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L150), [TC-015744](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L151), [TC-015749](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L156), [TC-015750](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L157), [TC-015775](#tc-015775), [TC-015776](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L176), [TC-015777](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L177), [TC-015778](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L178), [TC-015779](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L179), [TC-015784](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L184), [TC-015785](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L185), [TC-015812](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L205), [TC-015813](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L206), [TC-015814](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L207), [TC-015815](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L208), [TC-015816](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L209), [TC-015821](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L214), [TC-015822](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L215), [TC-015836](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L226), [TC-015837](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L227), [TC-015838](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L228), [TC-015839](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L229), [TC-015848](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L238), [TC-015853](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L243), [TC-015855](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L244), [TC-015857](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L246), [TC-015858](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L247), [TC-015859](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L248), [TC-015860](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L249), [TC-015869](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L258), [TC-015874](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L263), [TC-015877](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L265), [TC-015878](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L266), [TC-015879](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L267), [TC-015880](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L268), [TC-015887](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L275), [TC-015891](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L279), [TC-015894](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L281), [TC-015895](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L282), [TC-015896](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L283), [TC-015897](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L284), [TC-015904](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L291), [TC-015908](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L295), [TC-015911](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L297), [TC-015912](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L298), [TC-015913](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L299), [TC-015914](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L300), [TC-015921](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L307), [TC-015925](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L311), [TC-015928](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L313), [TC-015929](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L314), [TC-015930](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L315), [TC-015931](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L316), [TC-015938](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L323), [TC-015942](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L327), [TC-015946](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L330), [TC-015947](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L331), [TC-015949](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L333), [TC-015954](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L337), [TC-015956](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L339), [TC-015957](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L340), [TC-015959](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L342), [TC-015965](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L347), [TC-015966](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L348), [TC-015968](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L350), [TC-015973](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L354), [TC-015974](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L355), [TC-015976](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L357), [TC-015981](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L361), [TC-015982](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L362), [TC-015984](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L364), [TC-015989](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L368), [TC-015990](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L369), [TC-015992](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L371), [TC-016000](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L377), [TC-016030](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L402), [TC-016033](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L405), [TC-016036](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L408), [TC-016038](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L410), [TC-016040](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L412), [TC-016042](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L414), [TC-016067](#tc-016067), [TC-016068](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L434), [TC-016069](#tc-016069), [TC-016070](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L436), [TC-016071](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L437), [TC-016072](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L438), [TC-016073](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L439), [TC-016075](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L441), [TC-016076](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L442), [TC-016077](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L443), [TC-016078](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L444), [TC-016079](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L445), [TC-016080](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L446), [TC-016081](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L447)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-015590](#tc-015590) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L17)) | `needs_client_input` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-015590.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step1.purchase.json), [TD-TC-015590.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step2.reversal.json) |
| [TC-015775](#tc-015775) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L175)) | `needs_client_input` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-015775.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step1.purchase.json), [TD-TC-015775.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step2.reversal.json) |
| [TC-016067](#tc-016067) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L433)) | `needs_client_input` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Sequence Number omitted → declined | Required field Sequence Number omitted | [TD-TC-016067.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016067.json) |
| [TC-016069](#tc-016069) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L435)) | `needs_client_input` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Account Number omitted → declined | Required field Account Number omitted | [TD-TC-016069.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016069.json) |
| [TC-015616](#tc-015616) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L42)) | `needs_client_input` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 STAR Debit card (transaction not supported) -> declined | [TD-TC-015616.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015616.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-015590 | 1 | [TD-TC-015590.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-015590 | 2 | [TD-TC-015590.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8011` | Prompt Code is not valid |
| TC-015775 | 1 | [TD-TC-015775.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-015775 | 1 | [TD-TC-015775.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step1.purchase.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-015775 | 2 | [TD-TC-015775.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8011` | Prompt Code is not valid |
| TC-015775 | 2 | [TD-TC-015775.step2.reversal.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step2.reversal.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-016067 | 1 | [TD-TC-016067.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016067.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-016067 | 1 | [TD-TC-016067.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016067.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031` | Table 030 (POS Condition Code) is missing |
| TC-016067 | 1 | [TD-TC-016067.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016067.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031` | The Credential on File indicators are missing |
| TC-016069 | 1 | [TD-TC-016069.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016069.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-016069 | 1 | [TD-TC-016069.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016069.json#L14), [TD-TC-016069.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016069.json#L15) → `Standard Message Data Segment → AccountNumber, CardDiscretionaryBlockData` | `(empty)` | The card data is empty (Account Number and Card Discretionary Block Data) |
| TC-016069 | 1 | [TD-TC-016069.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016069.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031` | Table 030 (POS Condition Code) is missing |
| TC-016069 | 1 | [TD-TC-016069.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016069.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031` | The Credential on File indicators are missing |
| TC-015616 | 1 | [TD-TC-015616.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015616.json#L10) → `Standard Message Data Segment → PromptCode` | `C011` | Prompt Code is not valid |

### Expected behavior

- A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.
- A value that meets: Transaction Type '8' = Purchase reversal; Card Type '011' = see Appendix E.
- Add Table 056 sub-table 09 (MasterCard MIT/CIT category).
- Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.
- Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).
- Fill in the Account Number and the expiry as MMYY from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.
- A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '011' = see Appendix E.

### Why this is a defect

- '0011' has Card Type '011', not 020 (Credit).
- Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category).
- This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions.
- Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category).
- This purchase must carry the Account Number and the expiry as MMYY, but Account Number and Card Discretionary Block Data are empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here.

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
- Appendix I. Variable Information Data Layouts - POS Condition Code (Table 030), PDF p.568 (printed Appendix I-19): "Required for all EMV transactions, all internet based transactions (Ex: Mobile Commerce, ecommerce and In App), and all Credential on File transactions." ([ATL105 text line 30379](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30379))
- Element 2 Account Number (Chapter 13), PDF p.364 (printed 13-24): "a variable length (up to 24 alphanumeric bytes) Account Number" ([ATL105 text line 21375](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21375))
- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.372 (printed 13-32): "For a card whose number has been manually entered, the expiration date is in MMYY format" ([ATL105 text line 21761](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21761))
- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.372 (printed 13-32): "Note: For all authorizations, merchants must send a value even for expired cards." ([ATL105 text line 21764](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21764))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "C Mail/Phone Reversal Mail/Telephone reversal/void" ([ATL105 text line 29437](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29437))

**Test data excerpt - [TC-015590](#tc-015590), step 1, `TD-TC-015590.step1.purchase.json` (selected fields, actual then expected):**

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

[TC-015850](#tc-015850), [TC-015851](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L241), [TC-015871](#tc-015871), [TC-015872](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L261), [TC-015889](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L277), [TC-015890](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L278), [TC-015906](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L293), [TC-015907](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L294), [TC-015923](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L309), [TC-015924](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L310), [TC-015940](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L325), [TC-015941](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L326), [TC-015950](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L334), [TC-015960](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L343), [TC-015969](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L351), [TC-015977](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L358), [TC-015985](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L365), [TC-015993](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L372)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-015850](#tc-015850) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L240)) | `requires_review` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-015850.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step1.auth-only.json), [TD-TC-015850.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step2.completion.json), [TD-TC-015850.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step3.totals.json) |
| [TC-015871](#tc-015871) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L260)) | `requires_review` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-015871.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step1.auth-only.json), [TD-TC-015871.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step2.completion.json), [TD-TC-015871.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-015850 | 3 | [TD-TC-015850.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-015871 | 3 | [TD-TC-015871.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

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

**Test data excerpt - [TC-015850](#tc-015850), step 3, `TD-TC-015850.step3.totals.json` (selected fields, actual then expected):**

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

[TC-015616](#tc-015616)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-015616](#tc-015616) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L42)) | `needs_client_input` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 STAR Debit card (transaction not supported) -> declined | [TD-TC-015616.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015616.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-015616 | - | test case record [test_cases.jsonl line 42](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L42) → `test_objective` | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 STAR Debit card (transaction not supported) -> declined`; expected Response Code `1` | The rule this negative test claims to break is not in ATL105 |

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

**Test data excerpt - [TC-015616](#tc-015616), step 1, `TD-TC-015616.json` (selected fields, actual then expected):**

```jsonc
// actual - line 2
"Financial Transaction Request": {
// expected
"Financial Transaction Request": {  // C-02: no change to the request - what must change is the test (its premise and the expected decline); see the finding
```

<a id="d4"></a>

## Defect 4: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready

**Priority:** High · **Kind:** Awaiting client input / run-time value · **Test cases:** 11 shown (444 in the run) · **Defect id:** I-01 (also in 27-11 (838 test cases))

<details><summary>All 444 test cases of the run with this defect (click to expand)</summary>

[TC-015574](#tc-015574), [TC-015575](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L2), [TC-015576](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L3), [TC-015577](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L4), [TC-015578](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L5), [TC-015579](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L6), [TC-015580](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L7), [TC-015581](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L8), [TC-015582](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L9), [TC-015583](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L10), [TC-015584](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L11), [TC-015585](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L12), [TC-015586](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L13), [TC-015587](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L14), [TC-015588](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L15), [TC-015589](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L16), [TC-015590](#tc-015590), [TC-015591](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L18), [TC-015592](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L19), [TC-015593](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L20), [TC-015594](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L21), [TC-015595](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L22), [TC-015596](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L23), [TC-015597](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L24), [TC-015598](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L25), [TC-015599](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L26), [TC-015600](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L27), [TC-015601](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L28), [TC-015602](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L29), [TC-015603](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L30), [TC-015604](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L31), [TC-015605](#tc-015605), [TC-015606](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L33), [TC-015607](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L34), [TC-015608](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L35), [TC-015609](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L36), [TC-015610](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L37), [TC-015611](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L38), [TC-015613](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L39), [TC-015614](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L40), [TC-015615](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L41), [TC-015616](#tc-015616), [TC-015617](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L43), [TC-015618](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L44), [TC-015619](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L45), [TC-015620](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L46), [TC-015621](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L47), [TC-015622](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L48), [TC-015623](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L49), [TC-015624](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L50), [TC-015625](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L51), [TC-015626](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L52), [TC-015627](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L53), [TC-015628](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L54), [TC-015629](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L55), [TC-015630](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L56), [TC-015631](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L57), [TC-015632](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L58), [TC-015633](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L59), [TC-015634](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L60), [TC-015635](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L61), [TC-015636](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L62), [TC-015637](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L63), [TC-015638](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L64), [TC-015639](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L65), [TC-015640](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L66), [TC-015641](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L67), [TC-015642](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L68), [TC-015643](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L69), [TC-015644](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L70), [TC-015645](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L71), [TC-015646](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L72), [TC-015647](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L73), [TC-015648](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L74), [TC-015649](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L75), [TC-015650](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L76), [TC-015651](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L77), [TC-015652](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L78), [TC-015653](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L79), [TC-015655](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L80), [TC-015656](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L81), [TC-015658](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L82), [TC-015659](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L83), [TC-015660](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L84), [TC-015661](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L85), [TC-015662](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L86), [TC-015664](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L87), [TC-015665](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L88), [TC-015666](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L89), [TC-015667](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L90), [TC-015670](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L91), [TC-015671](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L92), [TC-015672](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L93), [TC-015673](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L94), [TC-015674](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L95), [TC-015675](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L96), [TC-015676](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L97), [TC-015677](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L98), [TC-015678](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L99), [TC-015679](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L100), [TC-015680](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L101), [TC-015681](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L102), [TC-015682](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L103), [TC-015683](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L104), [TC-015684](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L105), [TC-015685](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L106), [TC-015687](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L107), [TC-015688](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L108), [TC-015691](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L109), [TC-015693](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L110), [TC-015694](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L111), [TC-015695](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L112), [TC-015696](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L113), [TC-015697](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L114), [TC-015699](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L115), [TC-015700](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L116), [TC-015701](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L117), [TC-015702](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L118), [TC-015705](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L119), [TC-015706](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L120), [TC-015707](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L121), [TC-015708](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L122), [TC-015709](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L123), [TC-015710](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L124), [TC-015711](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L125), [TC-015712](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L126), [TC-015713](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L127), [TC-015714](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L128), [TC-015715](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L129), [TC-015716](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L130), [TC-015717](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L131), [TC-015718](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L132), [TC-015719](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L133), [TC-015720](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L134), [TC-015722](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L135), [TC-015723](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L136), [TC-015726](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L137), [TC-015728](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L138), [TC-015729](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L139), [TC-015730](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L140), [TC-015731](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L141), [TC-015732](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L142), [TC-015734](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L143), [TC-015735](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L144), [TC-015736](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L145), [TC-015737](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L146), [TC-015740](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L147), [TC-015741](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L148), [TC-015742](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L149), [TC-015743](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L150), [TC-015744](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L151), [TC-015745](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L152), [TC-015746](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L153), [TC-015747](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L154), [TC-015748](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L155), [TC-015749](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L156), [TC-015750](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L157), [TC-015751](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L158), [TC-015752](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L159), [TC-015753](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L160), [TC-015754](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L161), [TC-015755](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L162), [TC-015757](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L163), [TC-015758](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L164), [TC-015761](#tc-015761), [TC-015763](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L166), [TC-015764](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L167), [TC-015765](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L168), [TC-015766](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L169), [TC-015767](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L170), [TC-015769](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L171), [TC-015770](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L172), [TC-015771](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L173), [TC-015772](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L174), [TC-015775](#tc-015775), [TC-015776](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L176), [TC-015777](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L177), [TC-015778](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L178), [TC-015779](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L179), [TC-015780](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L180), [TC-015781](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L181), [TC-015782](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L182), [TC-015783](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L183), [TC-015784](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L184), [TC-015785](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L185), [TC-015786](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L186), [TC-015787](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L187), [TC-015788](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L188), [TC-015789](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L189), [TC-015790](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L190), [TC-015791](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L191), [TC-015792](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L192), [TC-015796](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L193), [TC-015797](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L194), [TC-015798](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L195), [TC-015800](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L196), [TC-015801](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L197), [TC-015802](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L198), [TC-015803](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L199), [TC-015804](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L200), [TC-015806](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L201), [TC-015807](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L202), [TC-015808](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L203), [TC-015809](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L204), [TC-015812](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L205), [TC-015813](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L206), [TC-015814](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L207), [TC-015815](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L208), [TC-015816](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L209), [TC-015817](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L210), [TC-015818](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L211), [TC-015819](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L212), [TC-015820](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L213), [TC-015821](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L214), [TC-015822](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L215), [TC-015823](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L216), [TC-015824](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L217), [TC-015825](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L218), [TC-015826](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L219), [TC-015827](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L220), [TC-015829](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L221), [TC-015830](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L222), [TC-015833](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L223), [TC-015834](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L224), [TC-015835](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L225), [TC-015836](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L226), [TC-015837](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L227), [TC-015838](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L228), [TC-015839](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L229), [TC-015840](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L230), [TC-015841](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L231), [TC-015842](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L232), [TC-015843](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L233), [TC-015844](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L234), [TC-015845](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L235), [TC-015846](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L236), [TC-015847](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L237), [TC-015848](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L238), [TC-015849](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L239), [TC-015850](#tc-015850), [TC-015851](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L241), [TC-015852](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L242), [TC-015853](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L243), [TC-015855](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L244), [TC-015856](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L245), [TC-015857](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L246), [TC-015858](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L247), [TC-015859](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L248), [TC-015860](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L249), [TC-015861](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L250) and 194 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-015590](#tc-015590) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L17)) | `needs_client_input` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-015590.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step1.purchase.json), [TD-TC-015590.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step2.reversal.json) |
| [TC-015775](#tc-015775) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L175)) | `needs_client_input` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-015775.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step1.purchase.json), [TD-TC-015775.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step2.reversal.json) |
| [TC-016067](#tc-016067) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L433)) | `needs_client_input` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Sequence Number omitted → declined | Required field Sequence Number omitted | [TD-TC-016067.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016067.json) |
| [TC-016069](#tc-016069) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L435)) | `needs_client_input` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Account Number omitted → declined | Required field Account Number omitted | [TD-TC-016069.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016069.json) |
| [TC-015850](#tc-015850) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L240)) | `requires_review` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-015850.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step1.auth-only.json), [TD-TC-015850.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step2.completion.json), [TD-TC-015850.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step3.totals.json) |
| [TC-015871](#tc-015871) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L260)) | `requires_review` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-015871.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step1.auth-only.json), [TD-TC-015871.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step2.completion.json), [TD-TC-015871.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step3.totals.json) |
| [TC-015616](#tc-015616) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L42)) | `needs_client_input` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 STAR Debit card (transaction not supported) -> declined | [TD-TC-015616.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015616.json) |
| [TC-015574](#tc-015574) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-015574.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015574.step1.purchase.json), [TD-TC-015574.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015574.step2.reversal.json) |
| [TC-015605](#tc-015605) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L32)) | `requires_review` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-015605.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015605.step1.purchase.json), [TD-TC-015605.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015605.step2.totals.json) |
| [TC-015761](#tc-015761) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L165)) | `needs_client_input` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-015761.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015761.json) |
| [TC-015951](#tc-015951) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L335)) | `requires_review` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-015951.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step1.return.json), [TD-TC-015951.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-015590 | - | [TD-TC-015590.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step1.purchase.json#L9), [TD-TC-015590.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-015775 | - | [TD-TC-015775.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step1.purchase.json#L9), [TD-TC-015775.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-016067 | - | [TD-TC-016067.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016067.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-016069 | - | [TD-TC-016069.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016069.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-015850 | - | [TD-TC-015850.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step1.auth-only.json#L9), [TD-TC-015850.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-015871 | - | [TD-TC-015871.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step1.auth-only.json#L9), [TD-TC-015871.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-015616 | - | [TD-TC-015616.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015616.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-015574 | - | [TD-TC-015574.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015574.step1.purchase.json#L9), [TD-TC-015574.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015574.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-015605 | - | [TD-TC-015605.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015605.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-015761 | - | [TD-TC-015761.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015761.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-015951 | - | [TD-TC-015951.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |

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

**Test data excerpt - [TC-015590](#tc-015590), step 1, `TD-TC-015590.step1.purchase.json` (selected fields, actual then expected):**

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

**Priority:** High · **Kind:** Test data defect · **Test cases:** 6 shown (319 in the run) · **Defect id:** D-11 (also in 27-11 (11 test cases))

<details><summary>All 319 test cases of the run with this defect (click to expand)</summary>

[TC-015574](#tc-015574), [TC-015575](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L2), [TC-015576](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L3), [TC-015577](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L4), [TC-015578](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L5), [TC-015579](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L6), [TC-015580](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L7), [TC-015581](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L8), [TC-015582](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L9), [TC-015583](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L10), [TC-015584](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L11), [TC-015585](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L12), [TC-015586](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L13), [TC-015587](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L14), [TC-015588](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L15), [TC-015589](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L16), [TC-015595](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L22), [TC-015596](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L23), [TC-015597](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L24), [TC-015598](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L25), [TC-015601](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L28), [TC-015602](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L29), [TC-015603](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L30), [TC-015604](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L31), [TC-015605](#tc-015605), [TC-015606](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L33), [TC-015607](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L34), [TC-015608](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L35), [TC-015609](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L36), [TC-015610](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L37), [TC-015611](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L38), [TC-015613](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L39), [TC-015614](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L40), [TC-015615](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L41), [TC-015617](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L43), [TC-015618](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L44), [TC-015619](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L45), [TC-015620](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L46), [TC-015621](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L47), [TC-015622](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L48), [TC-015623](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L49), [TC-015624](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L50), [TC-015625](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L51), [TC-015626](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L52), [TC-015627](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L53), [TC-015628](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L54), [TC-015629](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L55), [TC-015630](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L56), [TC-015631](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L57), [TC-015632](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L58), [TC-015638](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L64), [TC-015639](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L65), [TC-015640](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L66), [TC-015641](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L67), [TC-015642](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L68), [TC-015645](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L71), [TC-015646](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L72), [TC-015647](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L73), [TC-015648](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L74), [TC-015649](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L75), [TC-015650](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L76), [TC-015651](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L77), [TC-015652](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L78), [TC-015653](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L79), [TC-015655](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L80), [TC-015656](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L81), [TC-015658](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L82), [TC-015659](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L83), [TC-015660](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L84), [TC-015661](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L85), [TC-015662](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L86), [TC-015664](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L87), [TC-015665](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L88), [TC-015666](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L89), [TC-015667](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L90), [TC-015675](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L96), [TC-015676](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L97), [TC-015677](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L98), [TC-015678](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L99), [TC-015681](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L102), [TC-015682](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L103), [TC-015683](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L104), [TC-015684](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L105), [TC-015685](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L106), [TC-015687](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L107), [TC-015688](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L108), [TC-015691](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L109), [TC-015693](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L110), [TC-015694](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L111), [TC-015695](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L112), [TC-015696](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L113), [TC-015697](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L114), [TC-015699](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L115), [TC-015700](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L116), [TC-015701](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L117), [TC-015702](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L118), [TC-015710](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L124), [TC-015711](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L125), [TC-015712](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L126), [TC-015713](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L127), [TC-015716](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L130), [TC-015717](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L131), [TC-015718](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L132), [TC-015719](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L133), [TC-015720](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L134), [TC-015722](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L135), [TC-015723](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L136), [TC-015726](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L137), [TC-015728](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L138), [TC-015729](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L139), [TC-015730](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L140), [TC-015731](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L141), [TC-015732](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L142), [TC-015734](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L143), [TC-015735](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L144), [TC-015736](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L145), [TC-015737](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L146), [TC-015745](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L152), [TC-015746](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L153), [TC-015747](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L154), [TC-015748](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L155), [TC-015751](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L158), [TC-015752](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L159), [TC-015753](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L160), [TC-015754](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L161), [TC-015755](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L162), [TC-015757](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L163), [TC-015758](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L164), [TC-015761](#tc-015761), [TC-015763](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L166), [TC-015764](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L167), [TC-015765](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L168), [TC-015766](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L169), [TC-015767](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L170), [TC-015769](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L171), [TC-015770](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L172), [TC-015771](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L173), [TC-015772](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L174), [TC-015780](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L180), [TC-015781](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L181), [TC-015782](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L182), [TC-015783](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L183), [TC-015786](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L186), [TC-015787](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L187), [TC-015788](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L188), [TC-015789](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L189), [TC-015790](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L190), [TC-015791](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L191), [TC-015792](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L192), [TC-015796](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L193), [TC-015797](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L194), [TC-015798](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L195), [TC-015800](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L196), [TC-015801](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L197), [TC-015802](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L198), [TC-015803](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L199), [TC-015804](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L200), [TC-015806](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L201), [TC-015807](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L202), [TC-015808](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L203), [TC-015809](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L204), [TC-015817](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L210), [TC-015818](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L211), [TC-015819](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L212), [TC-015820](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L213), [TC-015823](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L216), [TC-015824](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L217), [TC-015825](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L218), [TC-015826](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L219), [TC-015827](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L220), [TC-015829](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L221), [TC-015830](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L222), [TC-015833](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L223), [TC-015834](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L224), [TC-015835](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L225), [TC-015840](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L230), [TC-015841](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L231), [TC-015842](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L232), [TC-015843](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L233), [TC-015844](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L234), [TC-015845](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L235), [TC-015846](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L236), [TC-015847](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L237), [TC-015849](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L239), [TC-015850](#tc-015850), [TC-015851](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L241), [TC-015852](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L242), [TC-015856](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L245), [TC-015861](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L250), [TC-015862](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L251), [TC-015863](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L252), [TC-015864](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L253), [TC-015865](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L254), [TC-015866](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L255), [TC-015867](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L256), [TC-015868](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L257), [TC-015870](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L259), [TC-015871](#tc-015871), [TC-015872](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L261), [TC-015873](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L262), [TC-015876](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L264), [TC-015881](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L269), [TC-015882](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L270), [TC-015883](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L271), [TC-015884](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L272), [TC-015885](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L273), [TC-015886](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L274), [TC-015888](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L276), [TC-015889](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L277), [TC-015890](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L278), [TC-015893](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L280), [TC-015898](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L285), [TC-015899](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L286), [TC-015900](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L287), [TC-015901](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L288), [TC-015902](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L289), [TC-015903](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L290), [TC-015905](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L292), [TC-015906](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L293), [TC-015907](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L294), [TC-015910](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L296), [TC-015915](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L301), [TC-015916](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L302), [TC-015917](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L303), [TC-015918](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L304), [TC-015919](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L305), [TC-015920](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L306), [TC-015922](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L308), [TC-015923](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L309), [TC-015924](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L310), [TC-015927](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L312), [TC-015932](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L317), [TC-015933](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L318), [TC-015934](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L319), [TC-015935](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L320), [TC-015936](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L321), [TC-015937](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L322), [TC-015939](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L324), [TC-015940](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L325), [TC-015941](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L326), [TC-015944](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L328), [TC-015945](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L329), [TC-015948](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L332), [TC-015950](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L334), [TC-015951](#tc-015951), [TC-015952](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L336), [TC-015955](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L338), [TC-015958](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L341), [TC-015960](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L343), [TC-015961](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L344) and 69 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-015850](#tc-015850) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L240)) | `requires_review` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-015850.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step1.auth-only.json), [TD-TC-015850.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step2.completion.json), [TD-TC-015850.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step3.totals.json) |
| [TC-015871](#tc-015871) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L260)) | `requires_review` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-015871.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step1.auth-only.json), [TD-TC-015871.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step2.completion.json), [TD-TC-015871.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step3.totals.json) |
| [TC-015574](#tc-015574) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-015574.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015574.step1.purchase.json), [TD-TC-015574.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015574.step2.reversal.json) |
| [TC-015605](#tc-015605) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L32)) | `requires_review` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-015605.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015605.step1.purchase.json), [TD-TC-015605.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015605.step2.totals.json) |
| [TC-015761](#tc-015761) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L165)) | `needs_client_input` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-015761.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015761.json) |
| [TC-015951](#tc-015951) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L335)) | `requires_review` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-015951.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step1.return.json), [TD-TC-015951.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-015850 | 1 | [TD-TC-015850.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3011` | Prompt Code is not valid |
| TC-015850 | 2 | [TD-TC-015850.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-015850 | 3 | [TD-TC-015850.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | `DB  ` | Card Label (Totals) is not valid |
| TC-015871 | 1 | [TD-TC-015871.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | `3011` | Prompt Code is not valid |
| TC-015871 | 2 | [TD-TC-015871.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-015871 | 3 | [TD-TC-015871.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | `DB  ` | Card Label (Totals) is not valid |
| TC-015574 | 1 | [TD-TC-015574.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015574.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-015574 | 2 | [TD-TC-015574.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015574.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | `8011` | Prompt Code is not valid |
| TC-015605 | 1 | [TD-TC-015605.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015605.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-015605 | 2 | [TD-TC-015605.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015605.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `DB  ` | Card Label (Totals) is not valid |
| TC-015761 | 1 | [TD-TC-015761.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015761.json#L10) → `Standard Message Data Segment → PromptCode` | `0011` | Prompt Code is not valid |
| TC-015761 | 1 | [TD-TC-015761.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015761.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-015951 | 1 | [TD-TC-015951.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | `7011` | Prompt Code is not valid |
| TC-015951 | 2 | [TD-TC-015951.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `DB  ` | Card Label (Totals) is not valid |

### Expected behavior

- A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '011' = see Appendix E.
- A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.
- A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
- A value that meets: Transaction Type '8' = Purchase reversal; Card Type '011' = see Appendix E.
- Add Table 056 sub-table 09 (MasterCard MIT/CIT category).
- A value that meets: Transaction Type '7' = Merchandise return; Card Type '011' = see Appendix E.

### Why this is a defect

- '3011' has Card Type '011', not 020 (Credit).
- 'DB  ' is not the CC bucket of a MasterCard Credit card.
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
- Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08, PDF p.575 (printed Appendix I-26): "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." ([ATL105 text line 30662](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30662))
- Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02, PDF p.589 (printed Appendix I-40): "This field is required for all subsequent Credential on File transactions." ([ATL105 text line 31460](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L31460))
- Section 10.13.2.4.2 Stored Credential Use Cases, PDF p.144 (printed 10-65): "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." ([ATL105 text line 6708](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L6708))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "10 Credential on file" ([ATL105 text line 34760](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34760))
- Appendix G. Valid Transaction Type Codes, PDF p.546 (printed Appendix G-2): "7 Merchandise return Merchandise return/refund" ([ATL105 text line 29430](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29430))

**Test data excerpt - [TC-015850](#tc-015850), step 1, `TD-TC-015850.step1.auth-only.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // D-11: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '011' = see Appendix E.
```

<a id="d6"></a>

## Defect 6: 'Different terminal' negative tests use a terminal BUYPASS does not know

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (35 in the run) · **Defect id:** C-07 (also in 27-11 (49 test cases))

<details><summary>All 35 test cases of the run with this defect (click to expand)</summary>

[TC-015591](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L18), [TC-015594](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L21), [TC-015634](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L60), [TC-015637](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L63), [TC-015671](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L92), [TC-015674](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L95), [TC-015706](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L120), [TC-015709](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L123), [TC-015741](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L148), [TC-015744](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L151), [TC-015776](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L176), [TC-015779](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L179), [TC-015813](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L206), [TC-015816](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L209), [TC-015837](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L227), [TC-015839](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L229), [TC-015858](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L247), [TC-015860](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L249), [TC-015878](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L266), [TC-015880](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L268), [TC-015895](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L282), [TC-015897](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L284), [TC-015912](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L298), [TC-015914](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L300), [TC-015929](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L314), [TC-015931](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L316), [TC-015947](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L331), [TC-015957](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L340), [TC-015966](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L348), [TC-015974](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L355), [TC-015982](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L362), [TC-015990](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L369), [TC-016074](#tc-016074), [TC-016075](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L441), [TC-016076](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L442)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-016074](#tc-016074) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L440)) | `ready` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined | required segment 100 Standard Message Data Segment omitted | [TD-TC-016074.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016074.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-016074 | 1 | [TD-TC-016074.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016074.json) → `Standard Message Data Segment → TerminalIdentifier` | `None` | The 'different terminal' is a generated value not set up at BUYPASS |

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

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 6 shown (170 in the run) · **Defect id:** I-04 (also in 27-11 (243 test cases))

<details><summary>All 170 test cases of the run with this defect (click to expand)</summary>

[TC-015574](#tc-015574), [TC-015575](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L2), [TC-015576](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L3), [TC-015577](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L4), [TC-015578](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L5), [TC-015579](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L6), [TC-015580](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L7), [TC-015581](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L8), [TC-015582](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L9), [TC-015583](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L10), [TC-015584](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L11), [TC-015585](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L12), [TC-015586](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L13), [TC-015587](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L14), [TC-015588](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L15), [TC-015589](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L16), [TC-015590](#tc-015590), [TC-015591](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L18), [TC-015592](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L19), [TC-015593](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L20), [TC-015594](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L21), [TC-015595](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L22), [TC-015596](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L23), [TC-015597](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L24), [TC-015598](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L25), [TC-015599](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L26), [TC-015600](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L27), [TC-015601](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L28), [TC-015602](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L29), [TC-015603](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L30), [TC-015604](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L31), [TC-015605](#tc-015605), [TC-015606](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L33), [TC-015607](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L34), [TC-015608](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L35), [TC-015609](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L36), [TC-015610](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L37), [TC-015611](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L38), [TC-015613](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L39), [TC-015614](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L40), [TC-015615](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L41), [TC-015617](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L43), [TC-015618](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L44), [TC-015619](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L45), [TC-015620](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L46), [TC-015621](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L47), [TC-015622](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L48), [TC-015623](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L49), [TC-015624](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L50), [TC-015625](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L51), [TC-015626](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L52), [TC-015627](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L53), [TC-015628](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L54), [TC-015629](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L55), [TC-015630](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L56), [TC-015631](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L57), [TC-015632](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L58), [TC-015633](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L59), [TC-015634](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L60), [TC-015635](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L61), [TC-015636](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L62), [TC-015637](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L63), [TC-015638](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L64), [TC-015639](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L65), [TC-015640](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L66), [TC-015641](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L67), [TC-015642](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L68), [TC-015643](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L69), [TC-015644](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L70), [TC-015645](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L71), [TC-015646](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L72), [TC-015647](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L73), [TC-015648](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L74), [TC-015649](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L75), [TC-015650](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L76), [TC-015651](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L77), [TC-015652](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L78), [TC-015653](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L79), [TC-015655](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L80), [TC-015833](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L223), [TC-015834](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L224), [TC-015835](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L225), [TC-015836](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L226), [TC-015837](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L227), [TC-015838](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L228), [TC-015839](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L229), [TC-015840](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L230), [TC-015841](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L231), [TC-015842](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L232), [TC-015843](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L233), [TC-015844](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L234), [TC-015845](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L235), [TC-015846](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L236), [TC-015847](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L237), [TC-015848](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L238), [TC-015849](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L239), [TC-015850](#tc-015850), [TC-015851](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L241), [TC-015852](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L242), [TC-015853](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L243), [TC-015855](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L244), [TC-015856](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L245), [TC-015857](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L246), [TC-015858](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L247), [TC-015859](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L248), [TC-015860](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L249), [TC-015861](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L250), [TC-015862](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L251), [TC-015863](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L252), [TC-015864](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L253), [TC-015865](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L254), [TC-015866](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L255), [TC-015867](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L256), [TC-015868](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L257), [TC-015869](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L258), [TC-015870](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L259), [TC-015871](#tc-015871), [TC-015872](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L261), [TC-015873](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L262), [TC-015874](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L263), [TC-015944](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L328), [TC-015945](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L329), [TC-015946](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L330), [TC-015947](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L331), [TC-015948](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L332), [TC-015949](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L333), [TC-015950](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L334), [TC-015951](#tc-015951), [TC-015952](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L336), [TC-015954](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L337), [TC-015955](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L338), [TC-015956](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L339), [TC-015957](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L340), [TC-015958](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L341), [TC-015959](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L342), [TC-015960](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L343), [TC-015961](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L344), [TC-015962](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L345), [TC-015996](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L374), [TC-015997](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L375), [TC-015998](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L376), [TC-016000](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L377), [TC-016001](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L378), [TC-016002](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L379), [TC-016003](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L380), [TC-016017](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L389), [TC-016018](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L390), [TC-016023](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L395), [TC-016024](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L396), [TC-016029](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L401), [TC-016030](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L402), [TC-016031](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L403), [TC-016032](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L404), [TC-016033](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L405), [TC-016034](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L406), [TC-016043](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L415), [TC-016045](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L416), [TC-016055](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L421), [TC-016056](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L422), [TC-016061](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L427), [TC-016062](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L428), [TC-016068](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L434), [TC-016070](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L436), [TC-016072](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L438), [TC-016073](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L439), [TC-016076](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L442), [TC-016077](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L443), [TC-016078](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L444), [TC-016079](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L445), [TC-016080](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L446)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-015590](#tc-015590) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L17)) | `needs_client_input` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-015590.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step1.purchase.json), [TD-TC-015590.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step2.reversal.json) |
| [TC-015850](#tc-015850) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L240)) | `requires_review` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-015850.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step1.auth-only.json), [TD-TC-015850.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step2.completion.json), [TD-TC-015850.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step3.totals.json) |
| [TC-015871](#tc-015871) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L260)) | `requires_review` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-015871.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step1.auth-only.json), [TD-TC-015871.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step2.completion.json), [TD-TC-015871.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step3.totals.json) |
| [TC-015574](#tc-015574) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-015574.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015574.step1.purchase.json), [TD-TC-015574.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015574.step2.reversal.json) |
| [TC-015605](#tc-015605) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L32)) | `requires_review` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-015605.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015605.step1.purchase.json), [TD-TC-015605.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015605.step2.totals.json) |
| [TC-015951](#tc-015951) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L335)) | `requires_review` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-015951.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step1.return.json), [TD-TC-015951.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-015590 | - | [TD-TC-015590.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-015590 | - | [TD-TC-015590.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=AD9F6592D24A5974, 9F36=C95A, 9F37=9883D951, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-015850 | - | [TD-TC-015850.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-015850 | - | [TD-TC-015850.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=14C9D97F88B90609, 9F36=C4F2, 9F37=B7D7CB70, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-015871 | - | [TD-TC-015871.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-015871 | - | [TD-TC-015871.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=77F869A8943C38AC, 9F36=FDD5, 9F37=5FE838F8, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-015871 | - | [TD-TC-015871.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `22 tags, CVM 9F34 = 5E0302` | Contactless chip data reuses the contact tag set |
| TC-015574 | - | [TD-TC-015574.step1.purchase.json line 56](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015574.step1.purchase.json#L56) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-015574 | - | [TD-TC-015574.step1.purchase.json line 59](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015574.step1.purchase.json#L59) → `EMV Request Data Segment → EMVChipData` | `9F26=694C912FAA54ABA1, 9F36=BB23, 9F37=29F7B4C3, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-015605 | - | [TD-TC-015605.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015605.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-015605 | - | [TD-TC-015605.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015605.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=B3AA075B9470812B, 9F36=C756, 9F37=68CD8717, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-015951 | - | [TD-TC-015951.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-015951 | - | [TD-TC-015951.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=10E5FBA35E57253C, 9F36=3A2D, 9F37=F90C0893, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |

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

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 11 shown (446 in the run) · **Defect id:** I-12 (also in 27-11 (102 test cases))

<details><summary>All 446 test cases of the run with this defect (click to expand)</summary>

[TC-015574](#tc-015574), [TC-015575](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L2), [TC-015576](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L3), [TC-015577](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L4), [TC-015578](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L5), [TC-015579](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L6), [TC-015580](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L7), [TC-015581](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L8), [TC-015582](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L9), [TC-015583](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L10), [TC-015584](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L11), [TC-015585](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L12), [TC-015586](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L13), [TC-015587](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L14), [TC-015588](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L15), [TC-015589](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L16), [TC-015590](#tc-015590), [TC-015591](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L18), [TC-015592](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L19), [TC-015593](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L20), [TC-015594](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L21), [TC-015595](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L22), [TC-015596](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L23), [TC-015597](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L24), [TC-015598](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L25), [TC-015599](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L26), [TC-015600](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L27), [TC-015601](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L28), [TC-015602](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L29), [TC-015603](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L30), [TC-015604](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L31), [TC-015605](#tc-015605), [TC-015606](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L33), [TC-015607](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L34), [TC-015608](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L35), [TC-015609](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L36), [TC-015610](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L37), [TC-015611](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L38), [TC-015613](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L39), [TC-015614](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L40), [TC-015615](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L41), [TC-015616](#tc-015616), [TC-015617](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L43), [TC-015618](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L44), [TC-015619](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L45), [TC-015620](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L46), [TC-015621](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L47), [TC-015622](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L48), [TC-015623](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L49), [TC-015624](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L50), [TC-015625](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L51), [TC-015626](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L52), [TC-015627](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L53), [TC-015628](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L54), [TC-015629](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L55), [TC-015630](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L56), [TC-015631](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L57), [TC-015632](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L58), [TC-015633](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L59), [TC-015634](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L60), [TC-015635](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L61), [TC-015636](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L62), [TC-015637](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L63), [TC-015638](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L64), [TC-015639](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L65), [TC-015640](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L66), [TC-015641](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L67), [TC-015642](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L68), [TC-015643](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L69), [TC-015644](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L70), [TC-015645](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L71), [TC-015646](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L72), [TC-015647](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L73), [TC-015648](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L74), [TC-015649](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L75), [TC-015650](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L76), [TC-015651](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L77), [TC-015652](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L78), [TC-015653](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L79), [TC-015655](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L80), [TC-015656](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L81), [TC-015658](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L82), [TC-015659](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L83), [TC-015660](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L84), [TC-015661](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L85), [TC-015662](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L86), [TC-015664](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L87), [TC-015665](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L88), [TC-015666](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L89), [TC-015667](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L90), [TC-015670](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L91), [TC-015671](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L92), [TC-015672](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L93), [TC-015673](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L94), [TC-015674](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L95), [TC-015675](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L96), [TC-015676](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L97), [TC-015677](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L98), [TC-015678](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L99), [TC-015679](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L100), [TC-015680](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L101), [TC-015681](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L102), [TC-015682](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L103), [TC-015683](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L104), [TC-015684](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L105), [TC-015685](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L106), [TC-015687](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L107), [TC-015688](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L108), [TC-015691](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L109), [TC-015693](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L110), [TC-015694](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L111), [TC-015695](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L112), [TC-015696](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L113), [TC-015697](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L114), [TC-015699](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L115), [TC-015700](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L116), [TC-015701](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L117), [TC-015702](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L118), [TC-015705](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L119), [TC-015706](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L120), [TC-015707](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L121), [TC-015708](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L122), [TC-015709](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L123), [TC-015710](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L124), [TC-015711](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L125), [TC-015712](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L126), [TC-015713](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L127), [TC-015714](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L128), [TC-015715](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L129), [TC-015716](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L130), [TC-015717](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L131), [TC-015718](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L132), [TC-015719](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L133), [TC-015720](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L134), [TC-015722](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L135), [TC-015723](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L136), [TC-015726](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L137), [TC-015728](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L138), [TC-015729](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L139), [TC-015730](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L140), [TC-015731](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L141), [TC-015732](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L142), [TC-015734](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L143), [TC-015735](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L144), [TC-015736](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L145), [TC-015737](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L146), [TC-015740](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L147), [TC-015741](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L148), [TC-015742](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L149), [TC-015743](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L150), [TC-015744](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L151), [TC-015745](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L152), [TC-015746](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L153), [TC-015747](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L154), [TC-015748](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L155), [TC-015749](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L156), [TC-015750](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L157), [TC-015751](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L158), [TC-015752](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L159), [TC-015753](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L160), [TC-015754](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L161), [TC-015755](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L162), [TC-015757](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L163), [TC-015758](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L164), [TC-015761](#tc-015761), [TC-015763](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L166), [TC-015764](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L167), [TC-015765](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L168), [TC-015766](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L169), [TC-015767](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L170), [TC-015769](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L171), [TC-015770](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L172), [TC-015771](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L173), [TC-015772](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L174), [TC-015775](#tc-015775), [TC-015776](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L176), [TC-015777](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L177), [TC-015778](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L178), [TC-015779](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L179), [TC-015780](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L180), [TC-015781](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L181), [TC-015782](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L182), [TC-015783](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L183), [TC-015784](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L184), [TC-015785](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L185), [TC-015786](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L186), [TC-015787](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L187), [TC-015788](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L188), [TC-015789](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L189), [TC-015790](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L190), [TC-015791](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L191), [TC-015792](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L192), [TC-015796](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L193), [TC-015797](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L194), [TC-015798](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L195), [TC-015800](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L196), [TC-015801](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L197), [TC-015802](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L198), [TC-015803](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L199), [TC-015804](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L200), [TC-015806](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L201), [TC-015807](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L202), [TC-015808](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L203), [TC-015809](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L204), [TC-015812](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L205), [TC-015813](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L206), [TC-015814](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L207), [TC-015815](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L208), [TC-015816](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L209), [TC-015817](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L210), [TC-015818](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L211), [TC-015819](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L212), [TC-015820](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L213), [TC-015821](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L214), [TC-015822](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L215), [TC-015823](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L216), [TC-015824](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L217), [TC-015825](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L218), [TC-015826](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L219), [TC-015827](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L220), [TC-015829](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L221), [TC-015830](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L222), [TC-015833](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L223), [TC-015834](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L224), [TC-015835](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L225), [TC-015836](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L226), [TC-015837](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L227), [TC-015838](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L228), [TC-015839](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L229), [TC-015840](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L230), [TC-015841](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L231), [TC-015842](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L232), [TC-015843](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L233), [TC-015844](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L234), [TC-015845](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L235), [TC-015846](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L236), [TC-015847](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L237), [TC-015848](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L238), [TC-015849](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L239), [TC-015850](#tc-015850), [TC-015851](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L241), [TC-015852](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L242), [TC-015853](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L243), [TC-015855](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L244), [TC-015856](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L245), [TC-015857](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L246), [TC-015858](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L247), [TC-015859](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L248), [TC-015860](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L249), [TC-015861](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L250) and 196 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-015590](#tc-015590) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L17)) | `needs_client_input` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-015590.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step1.purchase.json), [TD-TC-015590.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step2.reversal.json) |
| [TC-015775](#tc-015775) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L175)) | `needs_client_input` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-015775.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step1.purchase.json), [TD-TC-015775.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step2.reversal.json) |
| [TC-016067](#tc-016067) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L433)) | `needs_client_input` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Sequence Number omitted → declined | Required field Sequence Number omitted | [TD-TC-016067.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016067.json) |
| [TC-016069](#tc-016069) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L435)) | `needs_client_input` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Account Number omitted → declined | Required field Account Number omitted | [TD-TC-016069.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016069.json) |
| [TC-015850](#tc-015850) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L240)) | `requires_review` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-015850.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step1.auth-only.json), [TD-TC-015850.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step2.completion.json), [TD-TC-015850.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step3.totals.json) |
| [TC-015871](#tc-015871) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L260)) | `requires_review` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-015871.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step1.auth-only.json), [TD-TC-015871.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step2.completion.json), [TD-TC-015871.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step3.totals.json) |
| [TC-015616](#tc-015616) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L42)) | `needs_client_input` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm) | Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 STAR Debit card (transaction not supported) -> declined | [TD-TC-015616.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015616.json) |
| [TC-015574](#tc-015574) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-015574.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015574.step1.purchase.json), [TD-TC-015574.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015574.step2.reversal.json) |
| [TC-015605](#tc-015605) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L32)) | `requires_review` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-015605.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015605.step1.purchase.json), [TD-TC-015605.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015605.step2.totals.json) |
| [TC-015761](#tc-015761) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L165)) | `needs_client_input` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-015761.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015761.json) |
| [TC-015951](#tc-015951) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L335)) | `requires_review` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-015951.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step1.return.json), [TD-TC-015951.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-015590 | 1 | [TD-TC-015590.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5569578306159267` | Declared stand-in (awaiting_client_value): Account Number |
| TC-015590 | 1 | [TD-TC-015590.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `27102014639347263110` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-015590 | 1 | [TD-TC-015590.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `10E3B094349814052C067BC5C0014945768F` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-015590 | 2 | [TD-TC-015590.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5569578306159267` | Declared stand-in (awaiting_client_value): Account Number |
| TC-015590 | 2 | [TD-TC-015590.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `2710` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-015775 | 1 | [TD-TC-015775.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5564445972388890` | Declared stand-in (awaiting_client_value): Account Number |
| TC-015775 | 1 | [TD-TC-015775.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0728` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-015775 | 1 | [TD-TC-015775.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `867C00081365FD31A6001FD11EC6C946DC90` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-015775 | 2 | [TD-TC-015775.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5564445972388890` | Declared stand-in (awaiting_client_value): Account Number |
| TC-015775 | 2 | [TD-TC-015775.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `2807` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-016067 | 1 | [TD-TC-016067.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016067.json#L14) → `Standard Message Data Segment → AccountNumber` | `5567516176026085` | Declared stand-in (awaiting_client_value): Account Number |
| TC-016067 | 1 | [TD-TC-016067.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016067.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1032` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-016067 | 1 | [TD-TC-016067.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016067.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `171E2C17DEF63A90303F273A5E7635A24C44` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-016069 | 1 | [TD-TC-016069.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016069.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `FE5D3BE8FD94F0978333EEC2B83FB6D743E4` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-015850 | 1 | [TD-TC-015850.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533718868105000` | Declared stand-in (awaiting_client_value): Account Number |
| TC-015850 | 1 | [TD-TC-015850.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `29072010457911223210` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-015850 | 1 | [TD-TC-015850.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `FB0F5B495F30E192664AE58B49F91F1B3BE1` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-015850 | 2 | [TD-TC-015850.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533718868105000` | Declared stand-in (awaiting_client_value): Account Number |
| TC-015850 | 2 | [TD-TC-015850.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `2907` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-015871 | 1 | [TD-TC-015871.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533116945104940` | Declared stand-in (awaiting_client_value): Account Number |
| TC-015871 | 1 | [TD-TC-015871.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `31102017270314493010` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| TC-015871 | 1 | [TD-TC-015871.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `F96E442CCDDEA4FF9FE5BB5AE079CD1E7F62` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |
| TC-015871 | 2 | [TD-TC-015871.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533116945104940` | Declared stand-in (awaiting_client_value): Account Number |
| TC-015871 | 2 | [TD-TC-015871.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `3110` | Declared stand-in (awaiting_client_value): Card Discretionary Block Data |
| + 5 more with the same kind of finding: [TC-015616](#tc-015616), [TC-015574](#tc-015574), [TC-015605](#tc-015605), [TC-015761](#tc-015761), [TC-015951](#tc-015951) | | | | |

### Expected behavior

- Client to supply the value; recalculate the segment length when it is filled in.

### Why it matters

- Declared stand-in: test_data_meta/TD-TC-015590.step1.purchase.meta.json lists AccountNumber = '5569578306159267' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5569578306159267'.
- Declared stand-in: test_data_meta/TD-TC-015590.step1.purchase.meta.json lists CardDiscretionaryBlockData = '27102014639347263110' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '27102014639347263110'.
- Declared stand-in: test_data_meta/TD-TC-015590.step1.purchase.meta.json lists EncryptedPINBlockData = '10E3B094349814052C067BC5C0014945768F' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '10E3B094349814052C067BC5C0014945768F'.
- Declared stand-in: test_data_meta/TD-TC-015590.step2.reversal.meta.json lists AccountNumber = '5569578306159267' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5569578306159267'.
- Declared stand-in: test_data_meta/TD-TC-015590.step2.reversal.meta.json lists CardDiscretionaryBlockData = '2710' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '2710'.
- Declared stand-in: test_data_meta/TD-TC-015775.step1.purchase.meta.json lists EncryptedPINBlockData = '867C00081365FD31A6001FD11EC6C946DC90' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '867C00081365FD31A6001FD11EC6C946DC90'.
- Declared stand-in: test_data_meta/TD-TC-016067.meta.json lists AccountNumber = '5567516176026085' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5567516176026085'.
- Declared stand-in: test_data_meta/TD-TC-016067.meta.json lists CardDiscretionaryBlockData = '1032' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '1032'.
- Declared stand-in: test_data_meta/TD-TC-016067.meta.json lists EncryptedPINBlockData = '171E2C17DEF63A90303F273A5E7635A24C44' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '171E2C17DEF63A90303F273A5E7635A24C44'.
- Declared stand-in: test_data_meta/TD-TC-016069.meta.json lists EncryptedPINBlockData = 'FE5D3BE8FD94F0978333EEC2B83FB6D743E4' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'FE5D3BE8FD94F0978333EEC2B83FB6D743E4'.
- Declared stand-in: test_data_meta/TD-TC-015850.step1.auth-only.meta.json lists AccountNumber = '5533718868105000' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5533718868105000'.
- Declared stand-in: test_data_meta/TD-TC-015850.step1.auth-only.meta.json lists CardDiscretionaryBlockData = '29072010457911223210' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '29072010457911223210'.
- Declared stand-in: test_data_meta/TD-TC-015850.step1.auth-only.meta.json lists EncryptedPINBlockData = 'FB0F5B495F30E192664AE58B49F91F1B3BE1' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'FB0F5B495F30E192664AE58B49F91F1B3BE1'.
- Declared stand-in: test_data_meta/TD-TC-015850.step2.completion.meta.json lists AccountNumber = '5533718868105000' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5533718868105000'.
- Declared stand-in: test_data_meta/TD-TC-015850.step2.completion.meta.json lists CardDiscretionaryBlockData = '2907' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '2907'.
- Declared stand-in: test_data_meta/TD-TC-015871.step1.auth-only.meta.json lists EncryptedPINBlockData = 'F96E442CCDDEA4FF9FE5BB5AE079CD1E7F62' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'F96E442CCDDEA4FF9FE5BB5AE079CD1E7F62'.
- Declared stand-in: test_data_meta/TD-TC-015616.meta.json lists CardDiscretionaryBlockData = '3010' as awaiting_client_value (replaced by expiration date YYMM (follow-on, p.105) of the client's test card, together with its Account Number). The validator reported D-09 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '3010'.
- Declared stand-in: test_data_meta/TD-TC-015574.step1.purchase.meta.json lists EncryptedPINBlockData = 'BFEDCA2210398F6A4579A2011CD6BB1039D7' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'BFEDCA2210398F6A4579A2011CD6BB1039D7'.
- Declared stand-in: test_data_meta/TD-TC-015605.step1.purchase.meta.json lists EncryptedPINBlockData = '32BA684AFAA4B6E591403E72E0CB012355CD' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '32BA684AFAA4B6E591403E72E0CB012355CD'.
- Declared stand-in: test_data_meta/TD-TC-015951.step1.return.meta.json lists AccountNumber = '5569914476457860' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5569914476457860'.
- Declared stand-in: test_data_meta/TD-TC-015951.step1.return.meta.json lists CardDiscretionaryBlockData = '32112013972871546310' as awaiting_client_value (replaced by data read from the card (p.371) of the client's test card, together with its Account Number). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Card Discretionary Block Data is sent although the test case omits it - The test case leaves Card Discretionary Block Data out (method awaiting_client_value), but the file sends '32112013972871546310'.
- Declared stand-in: test_data_meta/TD-TC-015951.step1.return.meta.json lists EncryptedPINBlockData = 'AA7956D6CD0F550A3353CA2C4E890B21EFAF' as awaiting_client_value (replaced by DUKPT PIN block from the client's debit test card and key; not included in follow-on transactions (p.105)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends 'AA7956D6CD0F550A3353CA2C4E890B21EFAF'.

### Acceptance criteria

- Client to supply the value; recalculate the segment length when it is filled in.

**Test data excerpt - [TC-015590](#tc-015590), step 1, `TD-TC-015590.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 14
"AccountNumber": "5569578306159267",
// expected
"AccountNumber": "5569578306159267",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
// actual - line 15
"CardDiscretionaryBlockData": "27102014639347263110",
// expected
"CardDiscretionaryBlockData": "27102014639347263110",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
// actual - line 16
"EncryptedPINBlockData": "10E3B094349814052C067BC5C0014945768F",
// expected
"EncryptedPINBlockData": "10E3B094349814052C067BC5C0014945768F",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d9"></a>

## Defect 9: Expiry format for stored credentials (entry mode 10) not stated

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 3 shown (36 in the run) · **Defect id:** S-01 (also in 27-11 (95 test cases))

<details><summary>All 36 test cases of the run with this defect (click to expand)</summary>

[TC-015761](#tc-015761), [TC-015763](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L166), [TC-015764](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L167), [TC-015765](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L168), [TC-015766](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L169), [TC-015767](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L170), [TC-015769](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L171), [TC-015770](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L172), [TC-015771](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L173), [TC-015772](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L174), [TC-015775](#tc-015775), [TC-015776](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L176), [TC-015777](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L177), [TC-015778](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L178), [TC-015779](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L179), [TC-015780](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L180), [TC-015781](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L181), [TC-015782](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L182), [TC-015783](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L183), [TC-015784](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L184), [TC-015785](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L185), [TC-015786](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L186), [TC-015787](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L187), [TC-015788](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L188), [TC-015789](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L189), [TC-015790](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L190), [TC-015791](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L191), [TC-015792](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L192), [TC-015796](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L193), [TC-015797](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L194), [TC-015855](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L244), [TC-015954](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L337), [TC-016000](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L377), [TC-016067](#tc-016067), [TC-016071](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L437), [TC-016075](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L441)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-015775](#tc-015775) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L175)) | `needs_client_input` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-015775.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step1.purchase.json), [TD-TC-015775.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step2.reversal.json) |
| [TC-016067](#tc-016067) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L433)) | `needs_client_input` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Sequence Number omitted → declined | Required field Sequence Number omitted | [TD-TC-016067.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016067.json) |
| [TC-015761](#tc-015761) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L165)) | `needs_client_input` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-015761.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015761.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-015775 | - | Card Discretionary Block Data (entry mode 10 steps) | `0728` | Expiry format for stored credentials is not stated |
| TC-016067 | - | Card Discretionary Block Data (entry mode 10 steps) | `1032` | Expiry format for stored credentials is not stated |
| TC-015761 | - | Card Discretionary Block Data (entry mode 10 steps) | `0828` | Expiry format for stored credentials is not stated |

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

## Defect 10: Other points to confirm

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 2 shown (23 in the run) · **Defect id:** S-05 (also in 27-11 (76 test cases))

<details><summary>All 23 test cases of the run with this defect (click to expand)</summary>

[TC-015834](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L224), [TC-015838](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L228), [TC-015839](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L229), [TC-015841](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L231), [TC-015842](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L232), [TC-015843](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L233), [TC-015844](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L234), [TC-015845](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L235), [TC-015846](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L236), [TC-015847](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L237), [TC-015850](#tc-015850), [TC-015853](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L243), [TC-015859](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L248), [TC-015860](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L249), [TC-015862](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L251), [TC-015863](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L252), [TC-015864](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L253), [TC-015865](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L254), [TC-015866](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L255), [TC-015867](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L256), [TC-015868](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L257), [TC-015871](#tc-015871), [TC-015874](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L263)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-015850](#tc-015850) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L240)) | `requires_review` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-015850.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step1.auth-only.json), [TD-TC-015850.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step2.completion.json), [TD-TC-015850.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step3.totals.json) |
| [TC-015871](#tc-015871) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L260)) | `requires_review` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-015871.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step1.auth-only.json), [TD-TC-015871.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step2.completion.json), [TD-TC-015871.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-015850 | 2 | TD-TC-015850.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |
| TC-015871 | 2 | TD-TC-015871.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |

### Expected behavior

- Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130.

### Why it matters

- ATL105 says EMV data is not required on reversal transactions, but it says nothing about completions. The completion is a preauthorized Purchase/Capture (it carries the authorization's Approval Number).

### Acceptance criteria

- Confirm with BUYPASS / SME.

**Specification reference (ATL105, word for word):**

- Section 10.14.2.4 Supported Transaction Types (EMV), PDF p.161 (printed 10-82): "EMV data is not required on Reversal transactions." ([ATL105 text line 7663](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L7663))
- Element 5 Approval Number (Chapter 13), PDF p.368 (printed 13-28): "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ([ATL105 text line 21570](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21570))

<a id="d11"></a>

## Defect 11: Totals Request device versions are generated placeholders

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 4 shown (50 in the run) · **Defect id:** I-05 (also in 27-11 (74 test cases))

<details><summary>All 50 test cases of the run with this defect (click to expand)</summary>

[TC-015604](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L31), [TC-015605](#tc-015605), [TC-015648](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L74), [TC-015649](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L75), [TC-015684](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L105), [TC-015685](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L106), [TC-015719](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L133), [TC-015720](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L134), [TC-015754](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L161), [TC-015755](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L162), [TC-015789](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L189), [TC-015790](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L190), [TC-015826](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L219), [TC-015827](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L220), [TC-015849](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L239), [TC-015850](#tc-015850), [TC-015851](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L241), [TC-015870](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L259), [TC-015871](#tc-015871), [TC-015872](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L261), [TC-015888](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L276), [TC-015889](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L277), [TC-015890](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L278), [TC-015905](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L292), [TC-015906](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L293), [TC-015907](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L294), [TC-015922](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L308), [TC-015923](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L309), [TC-015924](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L310), [TC-015939](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L324), [TC-015940](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L325), [TC-015941](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L326), [TC-015950](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L334), [TC-015951](#tc-015951), [TC-015960](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L343), [TC-015961](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L344), [TC-015969](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L351), [TC-015970](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L352), [TC-015977](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L358), [TC-015978](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L359), [TC-015985](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L365), [TC-015986](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L366), [TC-015993](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L372), [TC-015994](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L373), [TC-015997](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L375), [TC-016002](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L379), [TC-016006](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L382), [TC-016009](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L384), [TC-016012](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L386), [TC-016015](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L388)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-015850](#tc-015850) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L240)) | `requires_review` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-015850.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step1.auth-only.json), [TD-TC-015850.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step2.completion.json), [TD-TC-015850.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step3.totals.json) |
| [TC-015871](#tc-015871) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L260)) | `requires_review` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-015871.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step1.auth-only.json), [TD-TC-015871.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step2.completion.json), [TD-TC-015871.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step3.totals.json) |
| [TC-015605](#tc-015605) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L32)) | `requires_review` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-015605.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015605.step1.purchase.json), [TD-TC-015605.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015605.step2.totals.json) |
| [TC-015951](#tc-015951) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L335)) | `requires_review` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-015951.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step1.return.json), [TD-TC-015951.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-015850 | 3 | [TD-TC-015850.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step3.totals.json#L5) → `Totals Data Segment` | `DJOOK30I, W43SOZ3V, IRMVHXS5` | The device version fields of the Totals Request are generated values |
| TC-015871 | 3 | [TD-TC-015871.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step3.totals.json#L5) → `Totals Data Segment` | `YGTJWX8S, NBK0IVSU, LSTM3N92` | The device version fields of the Totals Request are generated values |
| TC-015605 | 2 | [TD-TC-015605.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015605.step2.totals.json#L5) → `Totals Data Segment` | `5S6UGQ3D, CQ4M9N2D, XNH5G5EC` | The device version fields of the Totals Request are generated values |
| TC-015951 | 2 | [TD-TC-015951.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step2.totals.json#L5) → `Totals Data Segment` | `CEV2J6M5, 8ESN2F7T, FH44MRD0` | The device version fields of the Totals Request are generated values |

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

**Test data excerpt - [TC-015850](#tc-015850), step 3, `TD-TC-015850.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d12"></a>

## Defect 12: Totals: Authorization Only (AO) bucket after the flow

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 2 shown (6 in the run) · **Defect id:** S-02 (also in 27-11 (10 test cases))

<details><summary>All 6 test cases of the run with this defect (click to expand)</summary>

[TC-015850](#tc-015850), [TC-015871](#tc-015871), [TC-015889](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L277), [TC-015906](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L293), [TC-015923](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L309), [TC-015940](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L325)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-015850](#tc-015850) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L240)) | `requires_review` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-015850.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step1.auth-only.json), [TD-TC-015850.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step2.completion.json), [TD-TC-015850.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step3.totals.json) |
| [TC-015871](#tc-015871) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L260)) | `requires_review` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-015871.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step1.auth-only.json), [TD-TC-015871.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step2.completion.json), [TD-TC-015871.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-015850 | 3 | [TD-TC-015850.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step3.totals.json#L5) → `Totals Data Segment` | `DB  ` | The Authorization Only step has no AO bucket in the totals |
| TC-015871 | 3 | [TD-TC-015871.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step3.totals.json#L5) → `Totals Data Segment` | `DB  ` | The Authorization Only step has no AO bucket in the totals |

### Expected behavior

- Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.

### Why it matters

- Section 12.6 lists Preauthorization (AO) as bucket 4, and the grand total leaves the AO bucket out. This flow has an approved Authorization Only, but only the DB bucket is sent. ATL105 says cancellations subtract from the AO bucket; it does not say whether a completed authorization stays in it.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" ([ATL105 text line 3719](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3719))

**Test data excerpt - [TC-015850](#tc-015850), step 3, `TD-TC-015850.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d13"></a>

## Defect 13: Expected Response Code not stated for a step, or several codes accepted

**Priority:** Medium · **Kind:** Test case issue to correct · **Test cases:** 2 shown (153 in the run) · **Defect id:** C-04 (also in 27-11 (299 test cases))

<details><summary>All 153 test cases of the run with this defect (click to expand)</summary>

[TC-015574](#tc-015574), [TC-015597](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L24), [TC-015598](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L25), [TC-015599](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L26), [TC-015601](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L28), [TC-015602](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L29), [TC-015603](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L30), [TC-015604](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L31), [TC-015617](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L43), [TC-015641](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L67), [TC-015642](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L68), [TC-015643](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L69), [TC-015645](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L71), [TC-015646](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L72), [TC-015647](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L73), [TC-015648](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L74), [TC-015677](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L98), [TC-015678](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L99), [TC-015679](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L100), [TC-015681](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L102), [TC-015682](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L103), [TC-015683](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L104), [TC-015684](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L105), [TC-015712](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L126), [TC-015713](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L127), [TC-015714](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L128), [TC-015716](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L130), [TC-015717](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L131), [TC-015718](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L132), [TC-015719](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L133), [TC-015747](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L154), [TC-015748](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L155), [TC-015749](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L156), [TC-015751](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L158), [TC-015752](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L159), [TC-015753](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L160), [TC-015754](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L161), [TC-015782](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L182), [TC-015783](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L183), [TC-015784](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L184), [TC-015786](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L186), [TC-015787](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L187), [TC-015788](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L188), [TC-015789](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L189), [TC-015819](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L212), [TC-015820](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L213), [TC-015821](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L214), [TC-015823](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L216), [TC-015824](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L217), [TC-015825](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L218), [TC-015826](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L219), [TC-015833](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L223), [TC-015840](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L230), [TC-015842](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L232), [TC-015843](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L233), [TC-015848](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L238), [TC-015849](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L239), [TC-015861](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L250), [TC-015863](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L252), [TC-015864](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L253), [TC-015869](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L258), [TC-015870](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L259), [TC-015881](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L269), [TC-015883](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L271), [TC-015884](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L272), [TC-015887](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L275), [TC-015888](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L276), [TC-015898](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L285), [TC-015900](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L287), [TC-015901](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L288), [TC-015904](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L291), [TC-015905](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L292), [TC-015915](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L301), [TC-015917](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L303), [TC-015918](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L304), [TC-015921](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L307), [TC-015922](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L308), [TC-015932](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L317), [TC-015934](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L319), [TC-015935](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L320), [TC-015938](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L323), [TC-015939](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L324), [TC-015944](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L328), [TC-015945](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L329), [TC-015946](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L330), [TC-015947](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L331), [TC-015948](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L332), [TC-015949](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L333), [TC-015950](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L334), [TC-015951](#tc-015951), [TC-015952](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L336), [TC-015955](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L338), [TC-015956](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L339), [TC-015957](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L340), [TC-015958](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L341), [TC-015959](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L342), [TC-015960](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L343), [TC-015961](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L344), [TC-015962](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L345), [TC-015964](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L346), [TC-015965](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L347), [TC-015966](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L348), [TC-015967](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L349), [TC-015968](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L350), [TC-015969](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L351), [TC-015970](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L352), [TC-015972](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L353), [TC-015973](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L354), [TC-015974](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L355), [TC-015975](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L356), [TC-015976](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L357), [TC-015977](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L358), [TC-015978](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L359), [TC-015980](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L360), [TC-015981](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L361), [TC-015982](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L362), [TC-015983](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L363), [TC-015984](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L364), [TC-015985](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L365), [TC-015986](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L366), [TC-015988](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L367), [TC-015989](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L368), [TC-015990](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L369), [TC-015991](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L370), [TC-015992](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L371), [TC-015993](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L372), [TC-015994](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L373), [TC-015996](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L374), [TC-015997](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L375), [TC-015998](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L376), [TC-016001](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L378), [TC-016002](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L379), [TC-016003](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L380), [TC-016005](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L381), [TC-016006](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L382), [TC-016008](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L383), [TC-016009](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L384), [TC-016011](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L385), [TC-016012](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L386), [TC-016014](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L387), [TC-016015](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L388), [TC-016030](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L402), [TC-016033](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L405), [TC-016036](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L408), [TC-016038](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L410), [TC-016040](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L412), [TC-016042](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L414), [TC-016055](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L421), [TC-016056](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L422), [TC-016057](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L423), [TC-016058](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L424), [TC-016059](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L425), [TC-016060](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L426)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-015574](#tc-015574) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-015574.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015574.step1.purchase.json), [TD-TC-015574.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015574.step2.reversal.json) |
| [TC-015951](#tc-015951) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L335)) | `requires_review` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-015951.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step1.return.json), [TD-TC-015951.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-015574 | - | test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)` | `expected_response.response_code (step 2)` = `null` | The test case accepts several Response Codes instead of one |
| TC-015951 | - | test case record [test_cases.jsonl line 335](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L335) → `step 1 expected_response` | `step 1 expected_response` = `null` | The test case does not state the expected Response Code |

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

<a id="d14"></a>

## Defect 14: Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (6 in the run) · **Defect id:** S-06 (also in 27-11 (8 test cases))

<details><summary>All 6 test cases of the run with this defect (click to expand)</summary>

[TC-015951](#tc-015951), [TC-015961](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L344), [TC-015970](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L352), [TC-015978](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L359), [TC-015986](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L366), [TC-015994](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L373)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-015951](#tc-015951) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L335)) | `requires_review` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-015951.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step1.return.json), [TD-TC-015951.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-015951 | 2 | [TD-TC-015951.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

### Why it matters

- Section 9.2: a Merchandise Return increases the count and decreases the dollar amount, so the card bucket nets to count 00001 and amount -$15.00. Card Type Total Amount (Element 15) is a fixed-length unsigned 8-digit amount and ATL105 does not say how a negative net amount is sent; the file sends 00000000.

### Acceptance criteria

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places" ([ATL105 text line 21868](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21868))

**Test data excerpt - [TC-015951](#tc-015951), step 2, `TD-TC-015951.step2.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; S-06: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
```

<a id="d15"></a>

## Defect 15: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Priority:** Low · **Kind:** Citation issue · **Test cases:** 3 shown (37 in the run) · **Defect id:** Q-03 (also in 27-11 (95 test cases))

<details><summary>All 37 test cases of the run with this defect (click to expand)</summary>

[TC-015576](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L3), [TC-015583](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L10), [TC-015584](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L11), [TC-015595](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L22), [TC-015619](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L45), [TC-015626](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L52), [TC-015627](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L53), [TC-015638](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L64), [TC-015656](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L81), [TC-015664](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L87), [TC-015675](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L96), [TC-015691](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L109), [TC-015699](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L115), [TC-015710](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L124), [TC-015726](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L137), [TC-015734](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L143), [TC-015745](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L152), [TC-015761](#tc-015761), [TC-015769](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L171), [TC-015780](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L180), [TC-015798](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L195), [TC-015806](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L201), [TC-015817](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L210), [TC-016067](#tc-016067), [TC-016068](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L434), [TC-016069](#tc-016069), [TC-016070](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L436), [TC-016071](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L437), [TC-016072](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L438), [TC-016073](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L439), [TC-016075](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L441), [TC-016076](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L442), [TC-016077](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L443), [TC-016078](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L444), [TC-016079](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L445), [TC-016080](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L446), [TC-016081](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L447)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-016067](#tc-016067) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L433)) | `needs_client_input` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Sequence Number omitted → declined | Required field Sequence Number omitted | [TD-TC-016067.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016067.json) |
| [TC-016069](#tc-016069) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L435)) | `needs_client_input` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Account Number omitted → declined | Required field Account Number omitted | [TD-TC-016069.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016069.json) |
| [TC-015761](#tc-015761) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L165)) | `needs_client_input` | BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-015761.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015761.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-016067 | - | test case record [test_cases.jsonl line 433](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L433) → `spec_basis[6]` | `spec_basis[6]` = `p.409: "Sequence Number: N max 6"` | The quote cited for p.409 is not word-for-word in ATL105 |
| TC-016069 | - | test case record [test_cases.jsonl line 435](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L435) → `spec_basis[1]` | `spec_basis[1]` = `p.363: "Account Number: ANS max 24"` | The quote cited for p.363 is not word-for-word in ATL105 |
| TC-015761 | - | test case record [test_cases.jsonl line 165](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L165) → `spec_basis[9]` | `spec_basis[9]` = `p.153: "stored credential POS Entry Mode value of '10'"` | The quote cited for p.153 is not word-for-word in ATL105 |

### Expected behavior

- Quote the text exactly as it appears: "Each transaction has a unique Sequence Number.".
- Quote the text exactly as it appears on the page.

### Why it matters

- The test case quotes "Sequence Number: N max 6" for p.409. Not word-for-word: all its words are on the cited page, but not in this form.

**BA explanation:** "Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule."

### Acceptance criteria

- Every spec_basis quote is ATL105 text, word for word, on the cited page and about this transaction.

**Specification reference (ATL105, word for word):**

- Element 86 Sequence Number (Chapter 13), PDF p.409 (printed 13-69): "Each transaction has a unique Sequence Number." ([ATL105 text line 23456](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23456))

<a id="not-defects"></a>

## Not defects (shown so they are not raised again)

One row per kind of finding with its first example; each test case section below lists its own.

| Kind | Finding (first example) | Test cases | Actual | Where | Why it is correct |
|---|---|---|---|---|---|
| Information | Join Account Number and expiry with '=' in the wire message | [TC-015590](#tc-015590), [TC-015775](#tc-015775), [TC-015850](#tc-015850), [TC-015871](#tc-015871), [TC-015616](#tc-015616), [TC-015574](#tc-015574) | `5569578306159267 / 2710` | [TD-TC-015590.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step2.reversal.json#L14), [TD-TC-015590.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5569578306159267=2710. No change in the test data. |
| Intended violation of a negative test (correct) | Step 2: same sequence number as the original - check failed | [TC-015590](#tc-015590), [TC-015775](#tc-015775) | `000002` | [TD-TC-015590.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `155901`). |
| Intended violation of a negative test (correct) | Sequence Number is empty | [TC-016067](#tc-016067), [TC-015616](#tc-015616) | `(empty)` | [TD-TC-016067.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016067.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Sequence Number.`). |
| Intended violation of a negative test (correct) | Segment 100 is missing | [TC-016074](#tc-016074) | `(absent)` | TD-TC-016074.json | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Add Segment 100.`). |

<a id="test-data"></a>

## Test data - actual and expected, per test case

For each test case: its findings (actual value, where it is, what it should be), the test data as delivered (click to expand) and the expected test data - the same file with every change; each changed line ends with a `//` comment naming the defect id. Values in `<...>` must come from the client, BUYPASS or the previous response.

<a id="tc-015590"></a>

### TC-015590 (BR10_TS1_TC19) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8011` (Purchase reversal), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 17](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L17) · **Every field against ATL105:** [Result_MD_Folder/TC-015590.md](Result_MD_Folder/TC-015590.md) · **Step-by-step guide:** [TC-015590-Manual-Validation.md](Manual%20Validation/TC-015590-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-015590.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-09 | Prompt Code is not valid | Test data defect | `8011` | [TD-TC-015590.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '011' = see Appendix E. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-015590.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=AD9F6592D24A5974, 9F36=C95A, 9F37=9883D951, 95=8000008000` | [TD-TC-015590.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-015590.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step1.purchase.json#L9), [TD-TC-015590.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5569578306159267` | [TD-TC-015590.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `27102014639347263110` | [TD-TC-015590.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `10E3B094349814052C067BC5C0014945768F` | [TD-TC-015590.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5569578306159267` | [TD-TC-015590.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2710` | [TD-TC-015590.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-015590.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `155901`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5569578306159267 / 2710` | [TD-TC-015590.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step2.reversal.json#L14), [TD-TC-015590.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5569578306159267=2710. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-015590.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5569578306159267",
      "CardDiscretionaryBlockData": "27102014639347263110",
      "EncryptedPINBlockData": "10E3B094349814052C067BC5C0014945768F",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "155901",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601039C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608AD9F6592D24A59749F2701809F3303E0F0C89F34035E03029F3501229F3602C95A9F37049883D9519F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-015590.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5569578306159267",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "27102014639347263110",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "10E3B094349814052C067BC5C0014945768F",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "155901",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601039C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608AD9F6592D24A59749F2701809F3303E0F0C89F34035E03029F3501229F3602C95A9F37049883D9519F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-015590.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5569578306159267",
      "CardDiscretionaryBlockData": "2710",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "BQDX19",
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

<details open><summary>Test data - expected, step 2: TD-TC-015590.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5569578306159267",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2710",  // INFO: the wire message sends AccountNumber '=' this value: 5569578306159267=2710; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('155901') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "BQDX19",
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

<a id="tc-015775"></a>

### TC-015775 (BR10_TS6_TC15) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8011` (Purchase reversal), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 175](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L175) · **Every field against ATL105:** [Result_MD_Folder/TC-015775.md](Result_MD_Folder/TC-015775.md) · **Step-by-step guide:** [TC-015775-Manual-Validation.md](Manual%20Validation/TC-015775-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-015775.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-015775.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step1.purchase.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| D-09 | Prompt Code is not valid | Test data defect | `8011` | [TD-TC-015775.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '011' = see Appendix E. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-015775.step2.reversal.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step2.reversal.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-015775.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step1.purchase.json#L9), [TD-TC-015775.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5564445972388890` | [TD-TC-015775.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0728` | [TD-TC-015775.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `867C00081365FD31A6001FD11EC6C946DC90` | [TD-TC-015775.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5564445972388890` | [TD-TC-015775.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2807` | [TD-TC-015775.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0728` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-015775.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `157751`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5564445972388890 / 2807` | [TD-TC-015775.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step2.reversal.json#L14), [TD-TC-015775.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5564445972388890=2807. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-015775.step1.purchase.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "108",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "5564445972388890",
      "CardDiscretionaryBlockData": "0728",
      "EncryptedPINBlockData": "867C00081365FD31A6001FD11EC6C946DC90",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "157751",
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

<details open><summary>Test data - expected, step 1: TD-TC-015775.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "108",  // I-01: recalculate: 095 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "5564445972388890",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0728",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "867C00081365FD31A6001FD11EC6C946DC90",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "157751",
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

<details><summary>Test data - actual, step 2: TD-TC-015775.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5564445972388890",
      "CardDiscretionaryBlockData": "2807",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "36ENQT",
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

<details open><summary>Test data - expected, step 2: TD-TC-015775.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5564445972388890",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2807",  // INFO: the wire message sends AccountNumber '=' this value: 5564445972388890=2807; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('157751') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "36ENQT",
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

<a id="tc-016067"></a>

### TC-016067 (BR10_TS6_TC1) - Required field Sequence Number omitted

**Test name:** BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Sequence Number omitted → declined. **What the test does:** step 1 sends `0011` (POS Purchase/Capture), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 433](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L433) · **Every field against ATL105:** [Result_MD_Folder/TC-016067.md](Result_MD_Folder/TC-016067.md) · **Step-by-step guide:** [TC-016067-Manual-Validation.md](Manual%20Validation/TC-016067-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-016067.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016067.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-09 | Table 030 (POS Condition Code) is missing | Test data defect | `tables sent: 005, 031` | [TD-TC-016067.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016067.json#L27) → `Variable Information Data Segment` | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031` | [TD-TC-016067.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016067.json#L27) → `Variable Information Data Segment` | Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| Q-03 | The quote cited for p.409 is not word-for-word in ATL105 | Citation issue | `spec_basis[6]` = `p.409: "Sequence Number: N max 6"` | test case record [test_cases.jsonl line 433](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L433) → `spec_basis[6]` | Quote the text exactly as it appears: "Each transaction has a unique Sequence Number.". |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-016067.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016067.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567516176026085` | [TD-TC-016067.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016067.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `1032` | [TD-TC-016067.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016067.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `171E2C17DEF63A90303F273A5E7635A24C44` | [TD-TC-016067.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016067.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `1032` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |
| N-01 | Sequence Number is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-016067.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016067.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Sequence Number.`). |

<details><summary>Test data - actual, step 1: TD-TC-016067.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "102",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "5567516176026085",
      "CardDiscretionaryBlockData": "1032",
      "EncryptedPINBlockData": "171E2C17DEF63A90303F273A5E7635A24C44",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "",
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

<details open><summary>Test data - expected, step 1: TD-TC-016067.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "102",  // I-01: recalculate: 089 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "5567516176026085",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "1032",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "171E2C17DEF63A90303F273A5E7635A24C44",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "",  // N-01: different from step None ('Populate Sequence Number.') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<a id="tc-016069"></a>

### TC-016069 (BR10_TS6_TC2) - Required field Account Number omitted

**Test name:** BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture Required field Account Number omitted → declined. **What the test does:** step 1 sends `0011` (POS Purchase/Capture), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 435](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L435) · **Every field against ATL105:** [Result_MD_Folder/TC-016069.md](Result_MD_Folder/TC-016069.md) · **Step-by-step guide:** [TC-016069-Manual-Validation.md](Manual%20Validation/TC-016069-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-016069.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016069.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-09 | The card data is empty (Account Number and Card Discretionary Block Data) | Test data defect | `(empty)` | [TD-TC-016069.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016069.json#L14), [TD-TC-016069.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016069.json#L15) → `Standard Message Data Segment → AccountNumber, CardDiscretionaryBlockData` | Fill in the Account Number and the expiry as MMYY from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field. |
| D-09 | Table 030 (POS Condition Code) is missing | Test data defect | `tables sent: 005, 031` | [TD-TC-016069.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016069.json#L27) → `Variable Information Data Segment` | Add Table 030 (10 digits, values from Appendix Q) for the certified terminal. |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031` | [TD-TC-016069.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016069.json#L27) → `Variable Information Data Segment` | Add Table 032 sub-table 08 = 'C' (Credential on File); Table 049 sub-table 02 (Transaction Initiation Indicator 'C' or 'M'); Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| Q-03 | The quote cited for p.363 is not word-for-word in ATL105 | Citation issue | `spec_basis[1]` = `p.363: "Account Number: ANS max 24"` | test case record [test_cases.jsonl line 435](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L435) → `spec_basis[1]` | Quote the text exactly as it appears on the page. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-016069.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016069.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `FE5D3BE8FD94F0978333EEC2B83FB6D743E4` | [TD-TC-016069.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016069.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-016069.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "",
      "CardDiscretionaryBlockData": "",
      "EncryptedPINBlockData": "FE5D3BE8FD94F0978333EEC2B83FB6D743E4",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "160691",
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

<details open><summary>Test data - expected, step 1: TD-TC-016069.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",  // I-01: recalculate: 075 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-09: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "",
      "CardDiscretionaryBlockData": "",
      "EncryptedPINBlockData": "FE5D3BE8FD94F0978333EEC2B83FB6D743E4",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "160691",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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

<a id="tc-015850"></a>

### TC-015850 (BR10_TS8_TC19) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3011` (POS Authorization Only), expected Response Code `2`; step 2 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 240](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L240) · **Every field against ATL105:** [Result_MD_Folder/TC-015850.md](Result_MD_Folder/TC-015850.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `3011` | [TD-TC-015850.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '011' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-015850.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `DB  ` | [TD-TC-015850.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-015850.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-015850.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=14C9D97F88B90609, 9F36=C4F2, 9F37=B7D7CB70, 95=8000008000` | [TD-TC-015850.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `DJOOK30I, W43SOZ3V, IRMVHXS5` | [TD-TC-015850.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-015850.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step1.auth-only.json#L9), [TD-TC-015850.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533718868105000` | [TD-TC-015850.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `29072010457911223210` | [TD-TC-015850.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `FB0F5B495F30E192664AE58B49F91F1B3BE1` | [TD-TC-015850.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533718868105000` | [TD-TC-015850.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `2907` | [TD-TC-015850.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-015850.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `DB  ` | [TD-TC-015850.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5533718868105000 / 2907` | [TD-TC-015850.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step2.completion.json#L14), [TD-TC-015850.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5533718868105000=2907. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-015850.step1.auth-only.json (click to expand)</summary>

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
      "AccountNumber": "5533718868105000",
      "CardDiscretionaryBlockData": "29072010457911223210",
      "EncryptedPINBlockData": "FB0F5B495F30E192664AE58B49F91F1B3BE1",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "158501",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601019C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260814C9D97F88B906099F2701809F3303E0F0C89F34035E03029F3501229F3602C4F29F3704B7D7CB709F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-015850.step1.auth-only.json (changed lines end with //)</summary>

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
      "AccountNumber": "5533718868105000",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "29072010457911223210",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "FB0F5B495F30E192664AE58B49F91F1B3BE1",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "158501",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601019C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260814C9D97F88B906099F2701809F3303E0F0C89F34035E03029F3501229F3602C4F29F3704B7D7CB709F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-015850.step2.completion.json (click to expand)</summary>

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
      "AccountNumber": "5533718868105000",
      "CardDiscretionaryBlockData": "2907",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "158501",
      "ApprovalNumber": "MR95Q3",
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

<details open><summary>Test data - expected, step 2: TD-TC-015850.step2.completion.json (changed lines end with //)</summary>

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
      "AccountNumber": "5533718868105000",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2907",  // INFO: the wire message sends AccountNumber '=' this value: 5533718868105000=2907; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "158501",
      "ApprovalNumber": "MR95Q3",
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

<details><summary>Test data - actual, step 3: TD-TC-015850.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "DJOOK30I",
      "SoftwareVersion": "W43SOZ3V",
      "FirmwareVersion": "IRMVHXS5",
      "SequenceNumber": "158502",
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

<details open><summary>Test data - expected, step 3: TD-TC-015850.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "DJOOK30I",
      "SoftwareVersion": "W43SOZ3V",
      "FirmwareVersion": "IRMVHXS5",
      "SequenceNumber": "158502",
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

<a id="tc-015871"></a>

### TC-015871 (BR10_TS9_TC16) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3011` (POS Authorization Only), expected Response Code `2`; step 2 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 260](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L260) · **Every field against ATL105:** [Result_MD_Folder/TC-015871.md](Result_MD_Folder/TC-015871.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `3011` | [TD-TC-015871.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '011' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-015871.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `DB  ` | [TD-TC-015871.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-015871.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-015871.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=77F869A8943C38AC, 9F36=FDD5, 9F37=5FE838F8, 95=8000008000` | [TD-TC-015871.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-04 | Contactless chip data reuses the contact tag set | Awaiting client input / run-time value | `22 tags, CVM 9F34 = 5E0302` | [TD-TC-015871.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `YGTJWX8S, NBK0IVSU, LSTM3N92` | [TD-TC-015871.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-015871.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step1.auth-only.json#L9), [TD-TC-015871.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533116945104940` | [TD-TC-015871.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `31102017270314493010` | [TD-TC-015871.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `F96E442CCDDEA4FF9FE5BB5AE079CD1E7F62` | [TD-TC-015871.step1.auth-only.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step1.auth-only.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533116945104940` | [TD-TC-015871.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3110` | [TD-TC-015871.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-015871.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `DB  ` | [TD-TC-015871.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5533116945104940 / 3110` | [TD-TC-015871.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step2.completion.json#L14), [TD-TC-015871.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5533116945104940=3110. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-015871.step1.auth-only.json (click to expand)</summary>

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
      "AccountNumber": "5533116945104940",
      "CardDiscretionaryBlockData": "31102017270314493010",
      "EncryptedPINBlockData": "F96E442CCDDEA4FF9FE5BB5AE079CD1E7F62",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "158711",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601269C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260877F869A8943C38AC9F2701809F3303E0F0C89F34035E03029F3501229F3602FDD59F37045FE838F89F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-015871.step1.auth-only.json (changed lines end with //)</summary>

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
      "AccountNumber": "5533116945104940",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "31102017270314493010",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "F96E442CCDDEA4FF9FE5BB5AE079CD1E7F62",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "158711",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601269C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260877F869A8943C38AC9F2701809F3303E0F0C89F34035E03029F3501229F3602FDD59F37045FE838F89F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-015871.step2.completion.json (click to expand)</summary>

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
      "AccountNumber": "5533116945104940",
      "CardDiscretionaryBlockData": "3110",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "158711",
      "ApprovalNumber": "NPGVH6",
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

<details open><summary>Test data - expected, step 2: TD-TC-015871.step2.completion.json (changed lines end with //)</summary>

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
      "AccountNumber": "5533116945104940",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3110",  // INFO: the wire message sends AccountNumber '=' this value: 5533116945104940=3110; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "158711",
      "ApprovalNumber": "NPGVH6",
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

<details><summary>Test data - actual, step 3: TD-TC-015871.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "YGTJWX8S",
      "SoftwareVersion": "NBK0IVSU",
      "FirmwareVersion": "LSTM3N92",
      "SequenceNumber": "158712",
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

<details open><summary>Test data - expected, step 3: TD-TC-015871.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "YGTJWX8S",
      "SoftwareVersion": "NBK0IVSU",
      "FirmwareVersion": "LSTM3N92",
      "SequenceNumber": "158712",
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

<a id="tc-015616"></a>

### TC-015616 (BR10_TS1_TC44) - Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 STAR Debit card (transaction not supported) -> declined

**Test name:** BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm). **What the test does:** step 1 sends `C011` (Mail/Phone Reversal), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 42](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L42) · **Every field against ATL105:** [Result_MD_Folder/TC-015616.md](Result_MD_Folder/TC-015616.md) · **Step-by-step guide:** [TC-015616-Manual-Validation.md](Manual%20Validation/TC-015616-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Prompt Code is not valid | Test data defect | `C011` | [TD-TC-015616.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015616.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '011' = see Appendix E. |
| C-02 | The rule this negative test claims to break is not in ATL105 | Test case defect | `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 STAR Debit card (transaction not supported) -> declined`; expected Response Code `1` | test case record [test_cases.jsonl line 42](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L42) → `test_objective` | Remove or rewrite the test around a rule ATL105 states. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-015616.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015616.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560971061782176` | [TD-TC-015616.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015616.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3010` | [TD-TC-015616.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015616.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Approval Number is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-015616.json line 23](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015616.json#L23) → `Standard Message Data Segment → ApprovalNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Approval Number.`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560971061782176 / 3010` | [TD-TC-015616.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015616.json#L14), [TD-TC-015616.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015616.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560971061782176=3010. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-015616.json (click to expand)</summary>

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
      "AccountNumber": "5560971061782176",
      "CardDiscretionaryBlockData": "3010",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "156161",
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

<details open><summary>Test data - expected, step 1: TD-TC-015616.json (changed lines end with //)</summary>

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
      "AccountNumber": "5560971061782176",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3010",  // INFO: the wire message sends AccountNumber '=' this value: 5560971061782176=3010; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "156161",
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

<a id="tc-015574"></a>

### TC-015574 (BR10_TS1_TC3) - Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier

**Test name:** BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved. **What the test does:** step 1 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8011` (Purchase reversal), expected Response Code 0/2.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L1) · **Every field against ATL105:** [Result_MD_Folder/TC-015574.md](Result_MD_Folder/TC-015574.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-015574.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015574.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-11 | Prompt Code is not valid | Test data defect | `8011` | [TD-TC-015574.step2.reversal.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015574.step2.reversal.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '8' = Purchase reversal; Card Type '011' = see Appendix E. |
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 2)` = `null` | test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-015574.step1.purchase.json line 56](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015574.step1.purchase.json#L56) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=694C912FAA54ABA1, 9F36=BB23, 9F37=29F7B4C3, 95=8000008000` | [TD-TC-015574.step1.purchase.json line 59](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015574.step1.purchase.json#L59) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-015574.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015574.step1.purchase.json#L9), [TD-TC-015574.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015574.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532468240184361` | [TD-TC-015574.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015574.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `30092013410432271010` | [TD-TC-015574.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015574.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `BFEDCA2210398F6A4579A2011CD6BB1039D7` | [TD-TC-015574.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015574.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532468240184361` | [TD-TC-015574.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015574.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `3009` | [TD-TC-015574.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015574.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5532468240184361 / 3009` | [TD-TC-015574.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015574.step2.reversal.json#L14), [TD-TC-015574.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015574.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5532468240184361=3009. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-015574.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5532468240184361",
      "CardDiscretionaryBlockData": "30092013410432271010",
      "EncryptedPINBlockData": "BFEDCA2210398F6A4579A2011CD6BB1039D7",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "155741",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601159C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608694C912FAA54ABA19F2701809F3303E0F0C89F34035E03029F3501229F3602BB239F370429F7B4C39F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-015574.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5532468240184361",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "30092013410432271010",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "BFEDCA2210398F6A4579A2011CD6BB1039D7",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "155741",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601159C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608694C912FAA54ABA19F2701809F3303E0F0C89F34035E03029F3501229F3602BB239F370429F7B4C39F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-015574.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "5532468240184361",
      "CardDiscretionaryBlockData": "3009",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "155741",
      "ApprovalNumber": "S85BMN",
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

<details open><summary>Test data - expected, step 2: TD-TC-015574.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "5532468240184361",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3009",  // INFO: the wire message sends AccountNumber '=' this value: 5532468240184361=3009; I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "155741",
      "ApprovalNumber": "S85BMN",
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

<a id="tc-015605"></a>

### TC-015605 (BR10_TS1_TC34) - Running total / state: Purchase/Capture approved -> Totals Request

**Test name:** BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `0011` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 32](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L32) · **Every field against ATL105:** [Result_MD_Folder/TC-015605.md](Result_MD_Folder/TC-015605.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-015605.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015605.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `DB  ` | [TD-TC-015605.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015605.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-015605.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015605.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=B3AA075B9470812B, 9F36=C756, 9F37=68CD8717, 95=8000008000` | [TD-TC-015605.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015605.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `5S6UGQ3D, CQ4M9N2D, XNH5G5EC` | [TD-TC-015605.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015605.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-015605.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015605.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533404817185126` | [TD-TC-015605.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015605.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `27092012739525064310` | [TD-TC-015605.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015605.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `32BA684AFAA4B6E591403E72E0CB012355CD` | [TD-TC-015605.step1.purchase.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015605.step1.purchase.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-015605.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "5533404817185126",
      "CardDiscretionaryBlockData": "27092012739525064310",
      "EncryptedPINBlockData": "32BA684AFAA4B6E591403E72E0CB012355CD",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "156051",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601119C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608B3AA075B9470812B9F2701809F3303E0F0C89F34035E03029F3501229F3602C7569F370468CD87179F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-015605.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "5533404817185126",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "27092012739525064310",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "32BA684AFAA4B6E591403E72E0CB012355CD",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "156051",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601119C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608B3AA075B9470812B9F2701809F3303E0F0C89F34035E03029F3501229F3602C7569F370468CD87179F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-015605.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "5S6UGQ3D",
      "SoftwareVersion": "CQ4M9N2D",
      "FirmwareVersion": "XNH5G5EC",
      "SequenceNumber": "156052",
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

<details open><summary>Test data - expected, step 2: TD-TC-015605.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "5S6UGQ3D",
      "SoftwareVersion": "CQ4M9N2D",
      "FirmwareVersion": "XNH5G5EC",
      "SequenceNumber": "156052",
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

<a id="tc-015761"></a>

### TC-015761 (BR10_TS6_TC5) - Happy path: Purchase/Capture approved

**Test name:** BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved. **What the test does:** step 1 sends `0011` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 165](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L165) · **Every field against ATL105:** [Result_MD_Folder/TC-015761.md](Result_MD_Folder/TC-015761.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `0011` | [TD-TC-015761.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015761.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E. |
| D-11 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-015761.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015761.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| Q-03 | The quote cited for p.153 is not word-for-word in ATL105 | Citation issue | `spec_basis[9]` = `p.153: "stored credential POS Entry Mode value of '10'"` | test case record [test_cases.jsonl line 165](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L165) → `spec_basis[9]` | Quote the text exactly as it appears on the page. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-015761.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015761.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5567244799838840` | [TD-TC-015761.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015761.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `0828` | [TD-TC-015761.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015761.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `FE5D3BE8FD94F0978333EEC2B83FB6D743E4` | [TD-TC-015761.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015761.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0828` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |

<details><summary>Test data - actual, step 1: TD-TC-015761.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "108",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "5567244799838840",
      "CardDiscretionaryBlockData": "0828",
      "EncryptedPINBlockData": "FE5D3BE8FD94F0978333EEC2B83FB6D743E4",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "157611",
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

<details open><summary>Test data - expected, step 1: TD-TC-015761.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "108",  // I-01: recalculate: 095 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // D-11: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "5567244799838840",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0828",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "FE5D3BE8FD94F0978333EEC2B83FB6D743E4",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "157611",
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

<a id="tc-016074"></a>

### TC-016074 (BR10_TS2_TC1) - required segment 100 Standard Message Data Segment omitted

**Test name:** BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined. **What the test does:** step 1 sends `` (?), expected Response Code `1`.

**Status:** `ready` · **AI result:** REVIEW - Yes, after the points to confirm are answered · **Test case record:** [test_cases.jsonl line 440](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L440) · **Every field against ATL105:** [Result_MD_Folder/TC-016074.md](Result_MD_Folder/TC-016074.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| C-07 | The 'different terminal' is a generated value not set up at BUYPASS | To confirm with BUYPASS / SME | `None` | [TD-TC-016074.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016074.json) → `Standard Message Data Segment → TerminalIdentifier` | Use a second real terminal of the same merchant. |
| N-01 | Segment 100 is missing | Intended violation of a negative test (correct) | `(absent)` | TD-TC-016074.json | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Add Segment 100.`). |

<details><summary>Test data - actual, step 1: TD-TC-016074.json (click to expand)</summary>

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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601289C01009F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608AC275833048D83AD9F2701809F3303E0F0C89F34035E03029F3501229F360298539F3704B40D370F9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-016074.json (changed lines end with //)</summary>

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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601289C01009F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608AC275833048D83AD9F2701809F3303E0F0C89F34035E03029F3501229F360298539F3704B40D370F9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-015951"></a>

### TC-015951 (BR10_TS14_TC9) - Running total / state: Merchandise Return approved -> Totals Request

**Test name:** BUYPASS ATL105 STAR Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `7011` (Merchandise return), expected Response Code 0/2; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 335](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L335) · **Every field against ATL105:** [Result_MD_Folder/TC-015951.md](Result_MD_Folder/TC-015951.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Prompt Code is not valid | Test data defect | `7011` | [TD-TC-015951.step1.return.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step1.return.json#L10) → `Standard Message Data Segment → PromptCode` | A value that meets: Transaction Type '7' = Merchandise return; Card Type '011' = see Appendix E. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `DB  ` | [TD-TC-015951.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 1 expected_response` = `null` | test case record [test_cases.jsonl line 335](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L335) → `step 1 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-015951.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=10E5FBA35E57253C, 9F36=3A2D, 9F37=F90C0893, 95=8000008000` | [TD-TC-015951.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `CEV2J6M5, 8ESN2F7T, FH44MRD0` | [TD-TC-015951.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-015951.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5569914476457860` | [TD-TC-015951.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Card Discretionary Block Data | Awaiting client input / run-time value | `32112013972871546310` | [TD-TC-015951.step1.return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step1.return.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `AA7956D6CD0F550A3353CA2C4E890B21EFAF` | [TD-TC-015951.step1.return.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step1.return.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-06 | The totals do not match the transactions of the flow | To confirm with BUYPASS / SME | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-015951.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step2.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS how a negative net amount is reported in the Totals Request. |

<details><summary>Test data - actual, step 1: TD-TC-015951.step1.return.json (click to expand)</summary>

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
      "AccountNumber": "5569914476457860",
      "CardDiscretionaryBlockData": "32112013972871546310",
      "EncryptedPINBlockData": "AA7956D6CD0F550A3353CA2C4E890B21EFAF",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "159511",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601119C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260810E5FBA35E57253C9F2701809F3303E0F0C89F34035E03029F3501229F36023A2D9F3704F90C08939F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-015951.step1.return.json (changed lines end with //)</summary>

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
      "AccountNumber": "5569914476457860",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "32112013972871546310",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "EncryptedPINBlockData": "AA7956D6CD0F550A3353CA2C4E890B21EFAF",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "159511",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601119C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260810E5FBA35E57253C9F2701809F3303E0F0C89F34035E03029F3501229F36023A2D9F3704F90C08939F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-015951.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "CEV2J6M5",
      "SoftwareVersion": "8ESN2F7T",
      "FirmwareVersion": "FH44MRD0",
      "SequenceNumber": "159512",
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

<details open><summary>Test data - expected, step 2: TD-TC-015951.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "CEV2J6M5",
      "SoftwareVersion": "8ESN2F7T",
      "FirmwareVersion": "FH44MRD0",
      "SequenceNumber": "159512",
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

1. **Other negative tests that break a second rule besides the one under test** - open [TC-015590](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L17) and read the test name and objective, then open [TD-TC-015590.step1.purchase.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step1.purchase.json#L10) → `Standard Message Data Segment → PromptCode`: actual `0011`; expected: A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '011' = see Appendix E.
2. **Totals Request does not match the transactions of the flow** - open [TC-015850](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L240) and read the test name and objective, then open [TD-TC-015850.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step3.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Count 00001, amount 00001500, grand total 00001500
3. **Negative tests whose premise is not in ATL105 - the expected decline is not justified** - open [TC-015616](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L42) and read the test name and objective, then open test case record [test_cases.jsonl line 42](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L42) → `test_objective`: actual `test_objective` = `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 STAR Debit card (transaction not supported) -> declined`; expected Response Code `1`; expected: Remove or rewrite the test around a rule ATL105 states.
4. **The Terminal Identifier is a generated placeholder, yet the test cases are marked ready** - open [TC-015590](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L17) and read the test name and objective, then open [TD-TC-015590.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step1.purchase.json#L9), [TD-TC-015590.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821001`; expected: Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
5. **Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)** - open [TC-015850](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L240) and read the test name and objective, then open [TD-TC-015850.step1.auth-only.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step1.auth-only.json#L10) → `Standard Message Data Segment → PromptCode`: actual `3011`; expected: A value that meets: Transaction Type '3' = POS Authorization Only; Card Type '011' = see Appendix E.
6. **'Different terminal' negative tests use a terminal BUYPASS does not know** - open [TC-016074](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L440) and read the test name and objective, then open [TD-TC-016074.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016074.json) → `Standard Message Data Segment → TerminalIdentifier`: actual `None`; expected: Use a second real terminal of the same merchant.
7. **EMV chip data is generated, not captured from a card or simulator** - open [TC-015590](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L17) and read the test name and objective, then open [TD-TC-015590.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum`: actual `2012091700000100000102171`; expected: Confirm the checksum of the host's current CA Public Key file before execution.
8. **Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)** - open [TC-015590](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L17) and read the test name and objective, then open [TD-TC-015590.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber`: actual `5569578306159267`; expected: Client to supply the value; recalculate the segment length when it is filled in.
9. **Expiry format for stored credentials (entry mode 10) not stated** - open [TC-015775](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L175) and read the test name and objective, then open Card Discretionary Block Data (entry mode 10 steps): actual `0728`; expected: Confirm the expiry format for entry mode 10 with BUYPASS.
10. **Other points to confirm** - open [TC-015850](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L240) and read the test name and objective, then open TD-TC-015850.step2.completion.json: actual `(absent)`; expected: Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130.
11. **Totals Request device versions are generated placeholders** - open [TC-015850](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L240) and read the test name and objective, then open [TD-TC-015850.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step3.totals.json#L5) → `Totals Data Segment`: actual `DJOOK30I, W43SOZ3V, IRMVHXS5`; expected: Use the versions of the certified device that runs the test.
12. **Totals: Authorization Only (AO) bucket after the flow** - open [TC-015850](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L240) and read the test name and objective, then open [TD-TC-015850.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step3.totals.json#L5) → `Totals Data Segment`: actual `DB  `; expected: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
13. **Expected Response Code not stated for a step, or several codes accepted** - open [TC-015574](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L1) and read the test name and objective, then open test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)`: actual `expected_response.response_code (step 2)` = `null`; expected: State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
14. **Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts** - open [TC-015951](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L335) and read the test name and objective, then open [TD-TC-015951.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step2.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
15. **ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context** - open [TC-016067](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L433) and read the test name and objective, then open test case record [test_cases.jsonl line 433](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl#L433) → `spec_basis[6]`: actual `spec_basis[6]` = `p.409: "Sequence Number: N max 6"`; expected: Quote the text exactly as it appears: "Each transaction has a unique Sequence Number.".

## Summary for BA

**15 defects in 12 of the 12 test cases; 5 of them are high priority.**

Raised in the BA defect log:

- Negative tests whose premise is not in ATL105 - the expected decline is not justified - 1 test case(s) (BA review 19-11-2026 (Segment 108); new in this run (0 test cases in 27-11)).

Also found by the validator (high priority):

- Other negative tests that break a second rule besides the one under test - 5 test case(s) (also in 27-11 (3 test cases)).
- Totals Request does not match the transactions of the flow - 2 test case(s) (also in 27-11 (28 test cases)).
- The Terminal Identifier is a generated placeholder, yet the test cases are marked ready - 11 test case(s) (also in 27-11 (838 test cases)).
- Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) - 6 test case(s) (also in 27-11 (11 test cases)).

Medium and low priority: 'Different terminal' negative tests use a terminal BUYPASS does not know (1); EMV chip data is generated, not captured from a card or simulator (6); Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (11); Expiry format for stored credentials (entry mode 10) not stated (3); Other points to confirm (2); Totals Request device versions are generated placeholders (4); Totals: Authorization Only (AO) bucket after the flow (2); Expected Response Code not stated for a step, or several codes accepted (2); Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (1); ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (3).

The risk is misleading test results and coverage, not a demonstrated host defect: the requests must match the scenario each test claims, and nothing can run before the real client values are supplied.

## ATL105 v2026-5 compendium grounding

The validator quotes the ATL105 specification text of release 2026-4 (above). Every defect kind of this sheet is also linked to the rules of the BUYPASS ATL105 v2026-5 Reference Compendium (847 rules, recorded in `knowledge_base/atl105_knowledge.db`). **Basis** = the compendium rule states the requirement the defect checks; **related** = rules to read with the finding; **outside the compendium** = the requirement is in a chapter the compendium does not cover, so the 2026-4 text quoted above is the only basis. Each rule id below was checked against the knowledge base when this sheet was written.

| Defect id | Defect | Test cases in the run | Compendium basis (v2026-5) | Related rules | Outside the compendium |
|---|---|---:|---|---|---|
| D-09 | A negative test breaks more than the one rule it is meant to break | 127 | - | VARINFO-RULE-044, ELEM-A-RULE-112, CODE-RULE-033, ELEM-A-RULE-016 | - |
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | 18 | CODE-RULE-052, CODE-RULE-053, SEG-RULE-058, SEG-RULE-059 | SEG-RULE-057 | - |
| C-02 | Negative test premise contradicts ATL105 (the rule it claims to break does not exist) | 1 | - | SEG-RULE-061, SEG-RULE-043 | - |
| I-01 | Terminal Identifier is a generated placeholder | 444 | - | ELEM-A-RULE-111, ELEM-A-RULE-112, SEG-RULE-008 | - |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | 319 | - | SEG-RULE-007, SEG-RULE-012, VARINFO-RULE-013, VARINFO-RULE-044, VARINFO-RULE-098, VARINFO-RULE-059, SEG-RULE-116 | - |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | 35 | - | ELEM-A-RULE-112, CODE-RULE-033, VARINFO-RULE-084 | - |
| I-04 | EMV chip data is generated, not from a card / simulator | 170 | - | SEG-RULE-116, ELEM-B-RULE-083 | - |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | 153 | - | ELEM-A-RULE-090, ELEM-A-RULE-091, ELEM-A-RULE-092 | - |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | 446 | - | SEG-RULE-073, SEG-RULE-002 | - |
| I-05 | Totals Request device versions are generated placeholders | 50 | - | SEG-RULE-055, SEG-RULE-056 | - |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | 36 | - | CODE-RULE-024, VARINFO-RULE-060, ELEM-A-RULE-036, ELEM-A-RULE-016 | - |
| S-05 | Other points to confirm | 23 | - | - | - |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | 6 | - | CODE-RULE-053, SEG-RULE-058 | - |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | 6 | - | CODE-RULE-052 | - |
| Q-03 | Quote is not word-for-word | 36 | - | - | - |
| Q-04 | Citation or device checkpoint from an unrelated section or document | 1 | - | - | - |

Basis rules, word for word from the compendium:

- **CODE-RULE-052** (compendium p.292; spec p9-8): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8"
- **CODE-RULE-053** (compendium p.292; spec p9-8): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8"
- **SEG-RULE-058** (compendium p.39; spec p12-20): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)"
- **SEG-RULE-059** (compendium p.39; spec p12-20): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)"

### v2026-5 rule changes that touch this run

Segments sent by the run's requests: 100 (716), 105 (50), 111 (717), 130 (171). Appendix I tables sent in Segment 111: 003 (9), 004 (2), 005 (717), 006 (7), 007 (6), 009 (7), 012 (7), 014 (7), 018 (7), 028 (4), 029 (4), 030 (218), 031 (717), 032 (50), 040 (6), 041 (7), 042 (7), 049 (49), 055 (7), 060 (7), 082 (7).

4 rule(s) of these segments / tables are new or updated in v2026-5 - the AI review checks each one against the test data ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part A):

- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [new in v2026-5]: "Table 082 → TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes (new v2026-5) pI-88" - about info table I-082
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [new in v2026-5]: "Table 032 sub-table 11 → Reserved; not interpreted as Online Refund/Refund Authorization Indicator (new v2026-5) pI-27" - about info table I-032
- **ADDINFO-RULE-058** (compendium p.265; spec pK-30–pK-31) [new in v2026-5]: "Table 039 returned only when request had I-049/26; Table Length 001; value ∈ {1,2,3} (new v2026-5) pK-30–pK-31" - about info table I-049
- **ADDINFO-RULE-061** (compendium p.265; spec pK-33) [new in v2026-5]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y (new v2026-5) pK-33" - about info table I-049

Also new or updated, but about other card brands or networks only (not checked for a STAR Debit run): CODE-RULE-063, ELEM-B-RULE-140, VARINFO-RULE-195, VARINFO-RULE-197, ADDINFO-RULE-046, ADDINFO-RULE-051, ADDINFO-RULE-060, ADDINFO-RULE-062, ADDINFO-RULE-063.

Retired in v2026-5 and never used as a basis: VARINFO-RULE-063, VARINFO-RULE-160 (Online Refund - Table 032 sub-table 11 and Appendix X are Reserved).

## AI review (Copilot) - recorded in the ATL105 knowledge base

<!-- ATL105-KB:AI-REVIEW:BEGIN -->
Run key `star_debit:main:20261130-171110-313cc6` - 20 result(s) recorded by the AI / SME review between 2026-11-30T18:10 and 2026-11-30T18:24: NEEDS_SME 8 · REJECTED 7 · CONFIRMED 4 · COMPLIANT 1. Every rule id and quote was checked against the ATL105 v2026-5 compendium when it was recorded (`add-finding` refuses anything else); corrected results are replaced by their correction.

| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | Rationale | By |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `28c87418` | **NEEDS_SME** | TC-015596 | NONE | Segment 111 -> Table 082 | `9469; awaiting_client_value` | Unique TTN per open original IA; retained across its series | VARINFO-RULE-196 | medium | Worklist main A1: Opened TD-TC-015596.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. | copilot |
| 2 | `9c3a38e4` | **COMPLIANT** | TC-015617 | NONE | Segment 111 -> Table 032 | `08001I` | Do not send or interpret sub-table 11 as a refund authorization indicator | VARINFO-RULE-167 | high | Worklist main A2: Opened TD-TC-015617.json and its sidecar; Table 032 carries sub-table(s) 08, not the reserved sub-table 11. | copilot |
| 3 | `551deee1` | **NEEDS_SME** | TC-015761 | NONE | Request I-049/26; response K-039 | `I-049=021C; gating sub-table 26 absent; no captured response` | Check a returned Table 039 against its request gate | ADDINFO-RULE-058 | medium | Worklist main A3: Opened TD-TC-015761.json and its sidecar. The request lacks Table 049 sub-table 26, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 4 | `130d49b5` | **NEEDS_SME** | TC-015761 | NONE | Request I-049/27; response K-045 | `I-049=021C; gating sub-table 27 absent; no captured response` | Check a returned Table 045 against its request gate | ADDINFO-RULE-061 | medium | Worklist main A4: Opened TD-TC-015761.json and its sidecar. The request lacks Table 049 sub-table 27, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 5 | `a8421afb` | **REJECTED** | TC-015590 | D-09 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0011 (card type 011)` | An Appendix E-2b financial card type of the debit card family (011 is listed as '011 Debit checking Debit'); not 020 Credit | - | high | Worklist main C1: Opened TD-TC-015590.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a STAR Debit test and Appendix E-2b lists 011 as a financial Prompt Code card type of the debit card family; the 'not 020' finding is a framework false positive for t | copilot |
| 6 | `a142e1b4` | **CONFIRMED** | TC-015850 | D-01 (TOTALS_FLOW_MISMATCH) | Step 3 Segment 105 -> totals | `DB count 00001, amount 00000000, grand total 00000000` | count 00001, amount 00001500, grand total 00001500 for this flow | CODE-RULE-052 | high | Worklist main C2: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, bu | copilot |
| 7 | `923ef8fc` | **REJECTED** | TC-015616 | C-02 (X_NEG_PREMISE) | Test objective (negative premise) | `Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 STAR Debit card (transaction not supported) -> declined` | Keep the negative test: Mail/Phone Reversal is not a supported debit card transaction | - | high | Worklist main C3: Opened TD-TC-015616.json. The validator checks the premise against the credit card list of Section 10.1.2, but this is a test of STAR Debit: the debit card list of supported transactions does not include Mail/Phone Reversal, so the negative premise is grounded. | copilot |
| 8 | `114dbd2e` | **REJECTED** | TC-015574 | D-11 (FIELD_78) | Segment 100 -> PromptCode -> CardType | `0011 (card type 011)` | An Appendix E-2b financial card type of the debit card family (011 is listed as '011 Debit checking Debit'); not 020 Credit | - | high | Worklist main C4: Opened TD-TC-015574.step1.purchase.json. The validator expects card type 020 (Credit) on every request, but this is a STAR Debit test and Appendix E-2b lists 011 as a financial Prompt Code card type of the debit card family; the 'not 020' finding is a framework false positive for t | copilot |
| 9 | `549014d3` | **REJECTED** | TC-016074 | C-07 (X_NEG_RANDOM_TERMINAL) | Segment 100 -> TerminalIdentifier | `Segment 100 omitted; no TerminalIdentifier` | Do not infer a different generated terminal from an omitted segment | - | high | Worklist main C5: Opened TD-TC-016074.json. The negative objective (required segment 100 Standard Message Data Segment omitted) omits Segment 100; the finding's empty value comes from that design, not from an unregistered terminal. The recorded C-07 filter also treats the generated terminal as an en | copilot |
| 10 | `05a20ece` | **NEEDS_SME** | TC-015574 | C-04 (EXPECTED_RESPONSE_OPEN) | Expected Response Code | `any of 0, 2` | An operation-specific Response Code oracle | - | medium | Worklist main C6: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-015574.step1.purchase. | copilot |
| 11 | `1f760afa` | **NEEDS_SME** | TC-015761 | S-01 (COF_EXPIRY_FORMAT) | Segment 100 -> CardDiscretionaryBlockData | `0828` | Clarify the expiry format for stored credentials | ELEM-A-RULE-036 | medium | Worklist main C7: Opened TD-TC-015761.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. | copilot |
| 12 | `43cb09ab` | **NEEDS_SME** | TC-015850 | S-05 (EMV_COMPLETION_NO_CHIP_DATA) | Step 2 -> Segment 130 | `(absent)` | BUYPASS-confirmed chip-data requirements for this EMV completion | - | medium | Worklist main C8: Opened the original EMV request, the completion and their sidecars. The completion carries no chip-data segment; the worklist supplies no compendium basis that decides this completion-specific requirement. Files opened: TD-TC-015850.step1.auth-only.json, TD-TC-015850.step2.completi | copilot |
| 13 | `2c72959f` | **NEEDS_SME** | TC-015850 | S-02 (TOTALS_AO_BUCKET) | Segment 105 -> AO bucket | `DB  ` | Clarify the AO bucket treatment after the flow | CODE-RULE-053 | medium | Worklist main C9: Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-015850.step1.aut | copilot |
| 14 | `d85bdf89` | **NEEDS_SME** | TC-015951 | S-06 (TOTALS_NEGATIVE_NET) | Segment 105 -> totals | `count 00001, amount 00000000, grand total 00000000` | BUYPASS-confirmed encoding of a negative amount after the return | CODE-RULE-052 | medium | Worklist main C10: Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-015951.step1.return.json, TD-TC-015951.step2.totals.json. | copilot |
| 15 | `62493934` | **CONFIRMED** | TC-015574 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5532468240184361` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E1: Opened TD-TC-015574.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not  | copilot |
| 16 | `d3be4fa2` | **CONFIRMED** | TC-015590 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5569578306159267` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E2: Opened TD-TC-015590.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not  | copilot |
| 17 | `e86b3a30` | **REJECTED** | TC-015775 | D-09 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a STAR Debit card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P2 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-015775.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the  | copilot |
| 18 | `10f97c73` | **CONFIRMED** | TC-016067 | D-09 (TABLE_030_MISSING) | Step 1 Segment 111 -> Table 030 | `tables sent: 005, 031` | Table 030 (10 characters) for the certified terminal | VARINFO-RULE-044 | high | Additional review of easy-read card P3 (TABLE_030_MISSING, not in the worklist): opened TD-TC-016067.json and its sidecar. The step is a credential-on-file transaction (entry mode 10) and sends no Table 030; the negative objective ('Required field Sequence Number omitted') targets another rule, so t | copilot |
| 19 | `8286640d` | **REJECTED** | TC-015605 | D-11 (FIELD_105_13) | Step 2 Segment 105 -> CardLabel | `'DB'` | 'DB' (Section 9.2 category of this flow), as sent | - | high | Additional review of easy-read card P8 (FIELD_105_13, not in the worklist): opened TD-TC-015605.step1.purchase.json, TD-TC-015605.step2.totals.json. The totals request (line 20) uses the 'DB' category and debit card transactions, which Section 9.2 groups under 'DB'. The validator expects the CC buck | copilot |
| 20 | `2d68f97b` | **REJECTED** | TC-015761 | D-11 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a STAR Debit card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P9 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-015761.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/ | copilot |

Quoted compendium text (word for word, with the source it was verified in):

- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [result 1]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes"
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [result 2]: "Table 032 sub-table 11 → Reserved"
- **ADDINFO-RULE-058** (compendium p.265; spec pK-30–pK-31) [result 3]: "Table 039 returned only when request had I-049/26"
- **ADDINFO-RULE-061** (compendium p.265; spec pK-33) [result 4]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y"
- **compendium p.274** [result 5]: "011 Debit checking Debit"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 6]: "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount"
- **ATL105 2026-3, PDF p.95** [result 7]: "The following point-of-sale transactions are supported for debit card processing:"
- **compendium p.274** [result 8]: "011 Debit checking Debit"
- **ELEM-A-RULE-036** (compendium p.80; spec p13-32) [result 11]: "Manually keyed card → expiration date MMYY in No. 12"
- **CODE-RULE-053** (compendium p.292; spec p9-8) [result 13]: "Grand total excludes AO, SV1, SV3, SV4, HD"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 14]: "Merchandise Return +count/−amount"
- **ATL105 2026-3, PDF p.142** [result 17]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type"
- **VARINFO-RULE-044** (compendium p.258; spec pI-19) [result 18]: "EMV, internet (mCommerce, eCommerce, In-App) or COF txn → Table 030 present, 10 chars"
- **ATL105 2026-3, PDF p.69** [result 19]: "DB Debit"
- **ATL105 2026-3, PDF p.142** [result 20]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type"
<!-- ATL105-KB:AI-REVIEW:END -->

<a id="appendix"></a>

## Appendix - run files checked, documents and how this sheet was produced

The run's `MANIFEST.json` lists 1,606 files with their SHA-256; 1,606 of them are in the folder. Files these test cases use:

| File | SHA-256 | Same as MANIFEST.json |
|---|---|---|
| [test_cases/test_cases.jsonl](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_cases/test_cases.jsonl) | `5a171f33bb5326eb…` | yes |
| [test_data/TD-TC-015590.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step1.purchase.json) | `a1dc8f9d1d03b65f…` | yes |
| [test_data/TD-TC-015590.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015590.step2.reversal.json) | `1e576cd8e0e926c1…` | yes |
| [test_data/TD-TC-015775.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step1.purchase.json) | `5e480996c5dec0b2…` | yes |
| [test_data/TD-TC-015775.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015775.step2.reversal.json) | `d764b0c1f9164d26…` | yes |
| [test_data/TD-TC-016067.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016067.json) | `4a5a8e0e6024c573…` | yes |
| [test_data/TD-TC-016069.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016069.json) | `1d7ed8343888f014…` | yes |
| [test_data/TD-TC-015850.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step1.auth-only.json) | `ebe3af7a2ecb596a…` | yes |
| [test_data/TD-TC-015850.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step2.completion.json) | `7e91942cf03c6e6b…` | yes |
| [test_data/TD-TC-015850.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015850.step3.totals.json) | `6082a49ad0392416…` | yes |
| [test_data/TD-TC-015871.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step1.auth-only.json) | `58934c6fbb68c2e0…` | yes |
| [test_data/TD-TC-015871.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step2.completion.json) | `8f8bea7c09a292cb…` | yes |
| [test_data/TD-TC-015871.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015871.step3.totals.json) | `ea29c0f0b23885cd…` | yes |
| [test_data/TD-TC-015616.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015616.json) | `14b973fe28e91b46…` | yes |
| [test_data/TD-TC-015574.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015574.step1.purchase.json) | `5ec66ad37816a623…` | yes |
| [test_data/TD-TC-015574.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015574.step2.reversal.json) | `58654ce025e0d860…` | yes |
| [test_data/TD-TC-015605.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015605.step1.purchase.json) | `63c3411cfed33334…` | yes |
| [test_data/TD-TC-015605.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015605.step2.totals.json) | `df24d506033e6455…` | yes |
| [test_data/TD-TC-015761.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015761.json) | `cd730841cf6b34fe…` | yes |
| [test_data/TD-TC-016074.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-016074.json) | `9e12e4408b11eecc…` | yes |
| [test_data/TD-TC-015951.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step1.return.json) | `3281c968ff9f47c4…` | yes |
| [test_data/TD-TC-015951.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/star_debit/test_data/TD-TC-015951.step2.totals.json) | `b8c86b5e996a8679…` | yes |

The other 746 test data files of the run were read as well, for the checks across test cases (Sequence Number per terminal, identical requests).

| Document | What it is |
|---|---|
| [Result_MD_Folder/ATL105-TD-Validation-Summary.md](Result_MD_Folder/ATL105-TD-Validation-Summary.md) | Summary: every finding with the ATL105 section, PDF page, printed page and exact text, how to check it by hand and the fix |
| [Result_MD_Folder/TC-015590.md](Result_MD_Folder/TC-015590.md) | BR10_TS1_TC19: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-015775.md](Result_MD_Folder/TC-015775.md) | BR10_TS6_TC15: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-016067.md](Result_MD_Folder/TC-016067.md) | BR10_TS6_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-016069.md](Result_MD_Folder/TC-016069.md) | BR10_TS6_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-015850.md](Result_MD_Folder/TC-015850.md) | BR10_TS8_TC19: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-015871.md](Result_MD_Folder/TC-015871.md) | BR10_TS9_TC16: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-015616.md](Result_MD_Folder/TC-015616.md) | BR10_TS1_TC44: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-015574.md](Result_MD_Folder/TC-015574.md) | BR10_TS1_TC3: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-015605.md](Result_MD_Folder/TC-015605.md) | BR10_TS1_TC34: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-015761.md](Result_MD_Folder/TC-015761.md) | BR10_TS6_TC5: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-016074.md](Result_MD_Folder/TC-016074.md) | BR10_TS2_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-015951.md](Result_MD_Folder/TC-015951.md) | BR10_TS14_TC9: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Manual Validation/TC-015590-Manual-Validation.md](Manual%20Validation/TC-015590-Manual-Validation.md) | BR10_TS1_TC19: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-015775-Manual-Validation.md](Manual%20Validation/TC-015775-Manual-Validation.md) | BR10_TS6_TC15: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-016067-Manual-Validation.md](Manual%20Validation/TC-016067-Manual-Validation.md) | BR10_TS6_TC1: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-016069-Manual-Validation.md](Manual%20Validation/TC-016069-Manual-Validation.md) | BR10_TS6_TC2: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-015616-Manual-Validation.md](Manual%20Validation/TC-015616-Manual-Validation.md) | BR10_TS1_TC44: step-by-step manual validation guide with the ATL105 extracts |

Produced with (from `core-auth-ai-validation-framework/regression-artifact-validator`): `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\star_debit --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\star_debit" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc`. The validator ran on all 447 test cases of the run; this sheet covers the test cases above.

