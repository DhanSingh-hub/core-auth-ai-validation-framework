# Moneris (Canada) Credit run 65BR-27-11: defect demo sheet for the BA review

> <!-- ATL105-KB:EASY-READ --> **Easier to read:** [Moneris_(Canada)_Credit_Defect_Sheet_Easy_Read.md](Moneris_%28Canada%29_Credit_Defect_Sheet_Easy_Read.md) lists only the defects, each with one example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 2026-3 PDF page to check it by hand. This sheet keeps the full technical detail.

## Purpose and scope

This sheet validates the AI-generated run `moneris_canada_credit` (main run, 476 test cases) with the ATL105 validator and the ATL105 v2026-5 knowledge base. It shows what changed since the previous recorded run, every defect the validator finds with all affected test cases, and the actual and expected test data of representative test cases. Every finding was produced by the ATL105 validator from the test case definitions and their test data files, every ATL105 text quoted here was found word for word on its PDF page, and every compendium rule cited was checked against the knowledge base.

| Item | Value |
|---|---|
| Run | [moneris_canada_credit](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/) - MasterCard Credit run of 27 Nov 2026, build `atl105-full-generated-1d0704b14a` (only this run was used; its files were checked against the run's own MANIFEST.json - see the appendix) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf` |
| Test cases | [TC-016817](#tc-016817), [TC-016873](#tc-016873), [TC-017336](#tc-017336), [TC-017050](#tc-017050), [TC-017071](#tc-017071), [TC-016844](#tc-016844), [TC-016884](#tc-016884), [TC-017051](#tc-017051), [TC-016833](#tc-016833), [TC-017142](#tc-017142), [TC-017164](#tc-017164) |
| AI result | FAIL 10 · BLOCKED 1 |
| Readiness | 5 `requires_review`, 4 `needs_client_input`, 2 `blocked_verification` |

- **TC** = test case: what the test says it will exercise (`test_cases.jsonl`, one test case per line).
- **TD** = test data: the request prepared for transmission to the host (`test_data/TD-TC-....json`).
- **DS** = data segment (Segment 100, 111, ...); **on the wire** = actually included in the transmitted request.
- **Element** = ATL105 data element (Chapter 13); **Table** = Variable Information table in Segment 111 (Appendix I).
- **FAIL** = must be fixed; **BLOCKED** = cannot run until a client or run-time value is supplied; **REVIEW** = to correct or to confirm with BUYPASS.

These are composition defects in the delivered test cases and test data, found by reading them against ATL105 - not observed production failures. No host transactions were executed for this review.

## What changed since the 27-11 run

The same validator (same ATL105 rules) was run on the 27-11 run (`mastercard_Credit_27_11_24`, 839 test cases, 1,440 test data files: FAIL 34 · BLOCKED 804 · REVIEW 1) and on this run (476 test cases, 836 test data files: FAIL 347 · BLOCKED 129), so the counts below can be compared. Both runs are recorded in the ATL105 knowledge base (run keys `mastercard_Credit_27_11_24:main:20261127-171107-62a3bc` and `moneris_canada_credit:main:20261130-171101-775568`). A regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.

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

| Id | Defect | Kind | 27-11 (839 TCs) | this run (476 TCs) | Change |
|---|---|---|---:|---:|---|
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | Test data defect | 28 | 17 | fewer |
| D-07 | Test data does not meet a rule check written in its own test case | Test data defect | 0 | 13 | **new** |
| D-09 | A negative test breaks more than the one rule it is meant to break | Test data defect | 3 | 5 | more |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | Test data defect | 11 | 6 | fewer |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | Test data defect | 4 | 262 | more |
| D-16 | Follow-on step sends the keyed card's MMYY expiry instead of YYMM | Test data defect | 0 | 196 | **new** |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | Test case issue to correct | 299 | 175 | fewer |
| Q-02 | Quote is on a different page than cited | Citation issue | 1 | 0 | **fixed** |
| Q-03 | Quote is not word-for-word | Citation issue | 44 | 24 | fewer |
| Q-04 | Citation or device checkpoint from an unrelated section or document | Citation issue | 51 | 31 | fewer |
| I-01 | Terminal Identifier is a generated placeholder | Awaiting client input / run-time value | 838 | 475 | fewer |
| I-04 | EMV chip data is generated, not from a card / simulator | Awaiting client input / run-time value | 243 | 0 | **fixed** |
| I-05 | Totals Request device versions are generated placeholders | Awaiting client input / run-time value | 74 | 45 | fewer |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | Awaiting client input / run-time value | 102 | 476 | more |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | To confirm with BUYPASS / SME | 49 | 30 | fewer |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | To confirm with BUYPASS / SME | 95 | 0 | **fixed** |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | To confirm with BUYPASS / SME | 10 | 6 | fewer |
| S-05 | Other points to confirm | To confirm with BUYPASS / SME | 86 | 31 | fewer |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | To confirm with BUYPASS / SME | 8 | 5 | fewer |

New in this run: **D-16**, **D-07**. Gone: I-04, Q-02, S-01.

### Declared stand-in values

This run declares its run-time links and client values in `test_data_meta/<file>.meta.json` (`valueSubstitutions`), as its DELIVERY_CONTRACT.md describes: the test data carries a format-valid stand-in and the sidecar names what replaces it. 869 findings of checks that only compare the declared stand-in with the test case's placeholder (or with the original step) are reported as I-11 (run-time link) or I-12 (client value) - awaiting values, not defects (decision recorded in the knowledge base); each keeps the validator's own text. The AI review checks one example of each kind ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part E).

| Validator finding | Rule | Declared as | Reported as | Findings |
|---|---|---|---|---:|
| D-06 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 489 |
| D-09 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 367 |
| D-11 | `LINK_ACCOUNTNUMBER` | awaiting_client_value | I-12 | 13 |

## Defects in this sheet

**In the run** = test cases of the whole run (476) with the defect; **shown** = test cases of this sheet. Each defect section lists every affected test case of the run.

| Defect | In the run | Shown | Kind | Defect id | Priority |
|---|---:|---:|---|---|---|
| [1. Follow-on steps send the keyed card's expiry as MMYY instead of YYMM](#d1) | 196 | 3 | Test data defect | D-16 (new in this run (0 test cases in 27-11)) | High |
| [2. Other negative tests that break a second rule besides the one under test](#d2) | 5 | 1 | Test data defect | D-09 (also in 27-11 (3 test cases)) | High |
| [3. Card read from the chip or stripe, but the card data is only an MMYY expiry](#d3) | 262 | 10 | Test data defect | D-13 (also in 27-11 (4 test cases)) | High |
| [4. Totals Request does not match the transactions of the flow](#d4) | 17 | 3 | Test data defect | D-01 (also in 27-11 (28 test cases)) | High |
| [5. The Terminal Identifier is a generated placeholder, yet the test cases are marked ready](#d5) | 475 | 11 | Awaiting client input / run-time value | I-01 (also in 27-11 (838 test cases)) | High |
| [6. Test data does not meet a rule check written in its own test case](#d6) | 13 | 2 | Test data defect | D-07 (new in this run (0 test cases in 27-11)) | High |
| [7. Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)](#d7) | 6 | 1 | Test data defect | D-11 (also in 27-11 (11 test cases)) | High |
| [8. 'Different terminal' negative tests use a terminal BUYPASS does not know](#d8) | 30 | 1 | To confirm with BUYPASS / SME | C-07 (also in 27-11 (49 test cases)) | Medium |
| [9. Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed](#d9) | 5 | 1 | To confirm with BUYPASS / SME | S-05 (also in 27-11 (10 test cases)) | Medium |
| [10. Expected Response Code not stated for a step, or several codes accepted](#d10) | 175 | 2 | Test case issue to correct | C-04 (also in 27-11 (299 test cases)) | Medium |
| [11. Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)](#d11) | 476 | 11 | Awaiting client input / run-time value | I-12 (also in 27-11 (102 test cases)) | Medium |
| [12. Totals Request device versions are generated placeholders](#d12) | 45 | 4 | Awaiting client input / run-time value | I-05 (also in 27-11 (74 test cases)) | Medium |
| [13. Totals: Authorization Only (AO) bucket after the flow](#d13) | 6 | 2 | To confirm with BUYPASS / SME | S-02 (also in 27-11 (10 test cases)) | Medium |
| [14. Other points to confirm](#d14) | 26 | 2 | To confirm with BUYPASS / SME | S-05 (also in 27-11 (76 test cases)) | Medium |
| [15. Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts](#d15) | 5 | 1 | To confirm with BUYPASS / SME | S-06 (also in 27-11 (8 test cases)) | Medium |
| [16. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#d16) | 55 | 3 | Citation issue | Q-03, Q-04 (also in 27-11 (95 test cases)) | Low |

<a id="d1"></a>

## Defect 1: Follow-on steps send the keyed card's expiry as MMYY instead of YYMM

**Priority:** High · **Kind:** Test data defect · **Test cases:** 3 shown (196 in the run) · **Defect id:** D-16 (new in this run (0 test cases in 27-11))

<details><summary>All 196 test cases of the run with this defect (click to expand)</summary>

[TC-016817](#tc-016817), [TC-016832](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L12), [TC-016833](#tc-016833), [TC-016834](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L14), [TC-016835](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L15), [TC-016841](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L19), [TC-016842](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L20), [TC-016843](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L21), [TC-016845](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L23), [TC-016846](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L24), [TC-016847](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L25), [TC-016848](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L26), [TC-016849](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L27), [TC-016850](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L28), [TC-016851](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L29), [TC-016873](#tc-016873), [TC-016874](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L47), [TC-016875](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L48), [TC-016876](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L49), [TC-016881](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L53), [TC-016882](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L54), [TC-016883](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L55), [TC-016885](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L57), [TC-016886](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L58), [TC-016887](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L59), [TC-016888](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L60), [TC-016889](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L61), [TC-016890](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L62), [TC-016891](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L63), [TC-016912](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L79), [TC-016913](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L80), [TC-016914](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L81), [TC-016915](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L82), [TC-016921](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L86), [TC-016922](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L87), [TC-016923](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L88), [TC-016925](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L90), [TC-016926](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L91), [TC-016927](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L92), [TC-016928](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L93), [TC-016929](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L94), [TC-016930](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L95), [TC-016931](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L96), [TC-016952](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L112), [TC-016953](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L113), [TC-016954](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L114), [TC-016955](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L115), [TC-016960](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L119), [TC-016961](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L120), [TC-016962](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L121), [TC-016964](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L123), [TC-016965](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L124), [TC-016966](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L125), [TC-016967](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L126), [TC-016968](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L127), [TC-016969](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L128), [TC-016970](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L129), [TC-016991](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L145), [TC-016992](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L146), [TC-016993](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L147), [TC-016994](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L148), [TC-016999](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L152), [TC-017000](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L153), [TC-017001](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L154), [TC-017003](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L156), [TC-017004](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L157), [TC-017005](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L158), [TC-017006](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L159), [TC-017007](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L160), [TC-017008](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L161), [TC-017009](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L162), [TC-017016](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L168), [TC-017018](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L170), [TC-017019](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L171), [TC-017020](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L172), [TC-017021](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L173), [TC-017023](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L175), [TC-017024](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L176), [TC-017025](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L177), [TC-017026](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L178), [TC-017027](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L179), [TC-017028](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L180), [TC-017032](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L183), [TC-017035](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L186), [TC-017036](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L187), [TC-017039](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L190), [TC-017041](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L192), [TC-017042](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L193), [TC-017045](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L196), [TC-017047](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L198), [TC-017048](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L199), [TC-017049](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L200), [TC-017056](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L206), [TC-017057](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L207), [TC-017060](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L210), [TC-017062](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L212), [TC-017063](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L213), [TC-017066](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L216), [TC-017068](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L218), [TC-017069](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L219), [TC-017070](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L220), [TC-017077](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L226), [TC-017078](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L227), [TC-017081](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L230), [TC-017083](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L232), [TC-017084](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L233), [TC-017087](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L236), [TC-017089](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L238), [TC-017090](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L239), [TC-017091](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L240), [TC-017098](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L246), [TC-017099](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L247), [TC-017102](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L250), [TC-017104](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L252), [TC-017105](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L253), [TC-017108](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L256), [TC-017110](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L258), [TC-017111](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L259), [TC-017112](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L260), [TC-017119](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L266), [TC-017120](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L267), [TC-017123](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L270), [TC-017125](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L272), [TC-017126](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L273), [TC-017129](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L276), [TC-017131](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L278), [TC-017132](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L279), [TC-017133](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L280), [TC-017140](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L286), [TC-017141](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L287), [TC-017144](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L290), [TC-017146](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L292), [TC-017147](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L293), [TC-017148](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L294), [TC-017159](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L304), [TC-017160](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L305), [TC-017161](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L306), [TC-017162](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L307), [TC-017163](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L308), [TC-017167](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L311), [TC-017169](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L313), [TC-017170](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L314), [TC-017171](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L315), [TC-017172](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L316), [TC-017173](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L317), [TC-017178](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L321), [TC-017179](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L322), [TC-017180](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L323), [TC-017181](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L324), [TC-017182](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L325), [TC-017187](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L329), [TC-017188](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L330), [TC-017189](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L331), [TC-017190](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L332), [TC-017191](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L333), [TC-017196](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L337), [TC-017197](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L338), [TC-017198](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L339), [TC-017199](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L340), [TC-017200](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L341), [TC-017245](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L380), [TC-017248](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L383), [TC-017251](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L386), [TC-017254](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L389), [TC-017257](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L392), [TC-017275](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L410), [TC-017276](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L411), [TC-017277](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L412), [TC-017280](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L415), [TC-017281](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L416), [TC-017282](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L417), [TC-017285](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L420), [TC-017286](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L421), [TC-017287](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L422), [TC-017289](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L424), [TC-017292](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L427), [TC-017294](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L429), [TC-017297](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L432), [TC-017299](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L434), [TC-017302](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L437), [TC-017304](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L439), [TC-017307](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L442), [TC-017309](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L444), [TC-017312](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L447), [TC-017314](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L449), [TC-017317](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L452), [TC-017319](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L454), [TC-017322](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L457), [TC-017323](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L458), [TC-017324](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L459), [TC-017327](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L461), [TC-017328](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L462), [TC-017329](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L463), [TC-017332](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L465), [TC-017333](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L466), [TC-017334](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L467)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-016817](#tc-016817) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-016817.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step1.purchase.json), [TD-TC-016817.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step2.reversal.json) |
| [TC-016873](#tc-016873) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L46)) | `needs_client_input` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-016873.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016873.step1.purchase.json), [TD-TC-016873.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016873.step2.reversal.json) |
| [TC-016833](#tc-016833) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L13)) | `needs_client_input` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-016833.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016833.step1.purchase.json), [TD-TC-016833.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016833.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-016817 | 2 | [TD-TC-016817.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0629` | Card Discretionary Block Data is not valid |
| TC-016873 | 2 | [TD-TC-016873.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016873.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1031` | Card Discretionary Block Data is not valid |
| TC-016833 | 2 | [TD-TC-016833.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016833.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0131` | Card Discretionary Block Data is not valid |

### Expected behavior

- `CardDiscretionaryBlockData` = `2906` - the expiry as YYMM (the original's MMYY `0629` with month and year swapped), as every follow-on transaction sends it.

### Why this is a defect

- Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0629' (June 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2906'; the file repeats '0629', which read as YYMM is month '29' - not a valid month.
- Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1031' (October 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3110'; the file repeats '1031', which read as YYMM is month '31' - not a valid month.
- Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0131' (January 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3101'; the file repeats '0131', which read as YYMM is month '31' - not a valid month.

**BA explanation:** "A reversal, time-out reversal, cancellation or void is built from the card data stored with the original transaction, and ATL105 sends that card data as Account Number = YYMM. These follow-on steps copy the keyed MMYY expiry of the original (for example 0131 = January 2031), which read as YYMM is month 31. The follow-on can be rejected or not matched for a reason the test does not intend."

### Acceptance criteria

- Every follow-on step of a keyed original (Table 005 entry mode 01) sends the expiry as YYMM: month and year of the original's MMYY swapped (0131 -> 3101).
- The Segment 100 length does not change (4 characters either way).
- A regression check compares the follow-on expiry with the original's MMYY.

**Specification reference (ATL105, word for word):**

- Section 10.1.8.2 Track Support Requirements, PDF p.94 (printed 10-15): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." ([ATL105 text line 4564](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4564))
- Section 10.1.1.2 Track Support, PDF p.81 (printed 10-2): "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." ([ATL105 text line 4062](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4062))

**Test data excerpt - [TC-016817](#tc-016817), step 2, `TD-TC-016817.step2.reversal.json` (selected fields, actual then expected):**

```jsonc
// actual - line 15
"CardDiscretionaryBlockData": "0629",
// expected
"CardDiscretionaryBlockData": "2906",  // INFO: the wire message sends AccountNumber '=' this value: 5568560259207989=0629; D-16: expiry as YYMM - the original's MMYY 0629 with month and year swapped (follow-on transaction, Section 10.1.8.2)
```

<a id="d2"></a>

## Defect 2: Other negative tests that break a second rule besides the one under test

**Priority:** High · **Kind:** Test data defect · **Test cases:** 1 shown (5 in the run) · **Defect id:** D-09 (also in 27-11 (3 test cases))

<details><summary>All 5 test cases of the run with this defect (click to expand)</summary>

[TC-017336](#tc-017336), [TC-017338](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L470), [TC-017339](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L471), [TC-017342](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L474), [TC-017346](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L476)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-017336](#tc-017336) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L468)) | `needs_client_input` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Partial Approval Indicator omitted → declined | Required field Partial Approval Indicator omitted | [TD-TC-017336.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017336.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-017336 | 1 | [TD-TC-017336.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017336.json#L27) → `Variable Information Data Segment → VariableInformationSection[0]` | `021` | Table 005 value is not valid |

### Expected behavior

- 021

### Why this is a defect

- '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90).

**BA explanation:** "A negative test must break exactly one rule, so that the decline can only come from that rule. These requests also break another ATL105 rule (missing Table 030 / Credential on File indicators, wrong segment length, entry mode that does not fit the scenario), so the cause of a decline cannot be told."

### Acceptance criteria

- Every field except the one under test is valid for the scenario; the other rule named in each finding is fixed.
- A regression check validates the whole request of each negative test except its deliberate field.

**Specification reference (ATL105, word for word):**

- Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005), PDF p.555 (printed Appendix I-6): "Point-of-Service Entry Mode Information" ([ATL105 text line 29811](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29811))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.638 (printed Appendix J-1): "02 Magnetic stripe read with partial track data" ([ATL105 text line 34754](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34754))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.639 (printed Appendix J-2): "1 PIN entry capability (including both EMV Contact and Contactless)" ([ATL105 text line 34804](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34804))

<a id="d3"></a>

## Defect 3: Card read from the chip or stripe, but the card data is only an MMYY expiry

**Priority:** High · **Kind:** Test data defect · **Test cases:** 10 shown (262 in the run) · **Defect id:** D-13 (also in 27-11 (4 test cases))

<details><summary>All 262 test cases of the run with this defect (click to expand)</summary>

[TC-016817](#tc-016817), [TC-016818](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L2), [TC-016820](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L3), [TC-016821](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L4), [TC-016822](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L5), [TC-016823](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L6), [TC-016824](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L7), [TC-016826](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L8), [TC-016827](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L9), [TC-016828](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L10), [TC-016829](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L11), [TC-016832](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L12), [TC-016833](#tc-016833), [TC-016834](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L14), [TC-016835](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L15), [TC-016836](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L16), [TC-016838](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L17), [TC-016839](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L18), [TC-016841](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L19), [TC-016842](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L20), [TC-016843](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L21), [TC-016844](#tc-016844), [TC-016845](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L23), [TC-016846](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L24), [TC-016847](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L25), [TC-016848](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L26), [TC-016849](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L27), [TC-016850](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L28), [TC-016851](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L29), [TC-016852](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L30), [TC-016853](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L31), [TC-016854](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L32), [TC-016857](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L34), [TC-016858](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L35), [TC-016859](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L36), [TC-016861](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L37), [TC-016862](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L38), [TC-016863](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L39), [TC-016864](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L40), [TC-016865](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L41), [TC-016867](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L42), [TC-016868](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L43), [TC-016869](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L44), [TC-016870](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L45), [TC-016873](#tc-016873), [TC-016874](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L47), [TC-016875](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L48), [TC-016876](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L49), [TC-016877](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L50), [TC-016879](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L51), [TC-016880](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L52), [TC-016881](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L53), [TC-016882](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L54), [TC-016883](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L55), [TC-016884](#tc-016884), [TC-016885](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L57), [TC-016886](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L58), [TC-016887](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L59), [TC-016888](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L60), [TC-016889](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L61), [TC-016890](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L62), [TC-016891](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L63), [TC-016892](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L64), [TC-016893](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L65), [TC-016894](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L66), [TC-016897](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L68), [TC-016977](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L135), [TC-016979](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L136), [TC-016980](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L137), [TC-016981](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L138), [TC-016982](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L139), [TC-016983](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L140), [TC-016985](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L141), [TC-016986](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L142), [TC-016987](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L143), [TC-016988](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L144), [TC-016991](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L145), [TC-016992](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L146), [TC-016993](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L147), [TC-016994](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L148), [TC-016995](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L149), [TC-016997](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L150), [TC-016998](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L151), [TC-016999](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L152), [TC-017000](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L153), [TC-017001](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L154), [TC-017002](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L155), [TC-017003](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L156), [TC-017004](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L157), [TC-017005](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L158), [TC-017006](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L159), [TC-017007](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L160), [TC-017008](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L161), [TC-017009](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L162), [TC-017010](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L163), [TC-017011](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L164), [TC-017012](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L165), [TC-017015](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L167), [TC-017032](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L183), [TC-017033](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L184), [TC-017034](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L185), [TC-017035](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L186), [TC-017036](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L187), [TC-017037](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L188), [TC-017038](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L189), [TC-017039](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L190), [TC-017040](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L191), [TC-017041](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L192), [TC-017042](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L193), [TC-017043](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L194), [TC-017044](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L195), [TC-017045](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L196), [TC-017046](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L197), [TC-017047](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L198), [TC-017048](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L199), [TC-017049](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L200), [TC-017050](#tc-017050), [TC-017051](#tc-017051), [TC-017055](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L205), [TC-017056](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L206), [TC-017057](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L207), [TC-017058](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L208), [TC-017059](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L209), [TC-017060](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L210), [TC-017061](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L211), [TC-017062](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L212), [TC-017063](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L213), [TC-017064](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L214), [TC-017065](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L215), [TC-017066](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L216), [TC-017067](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L217), [TC-017068](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L218), [TC-017069](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L219), [TC-017070](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L220), [TC-017071](#tc-017071), [TC-017072](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L222), [TC-017118](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L265), [TC-017119](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L266), [TC-017120](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L267), [TC-017121](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L268), [TC-017122](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L269), [TC-017123](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L270), [TC-017124](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L271), [TC-017125](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L272), [TC-017126](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L273), [TC-017127](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L274), [TC-017128](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L275), [TC-017129](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L276), [TC-017130](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L277), [TC-017131](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L278), [TC-017132](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L279), [TC-017133](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L280), [TC-017134](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L281), [TC-017135](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L282), [TC-017154](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L299), [TC-017155](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L300), [TC-017157](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L302), [TC-017158](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L303), [TC-017159](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L304), [TC-017160](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L305), [TC-017161](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L306), [TC-017162](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L307), [TC-017163](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L308), [TC-017164](#tc-017164), [TC-017167](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L311), [TC-017168](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L312), [TC-017169](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L313), [TC-017170](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L314), [TC-017171](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L315), [TC-017172](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L316), [TC-017173](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L317), [TC-017174](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L318), [TC-017195](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L336), [TC-017196](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L337), [TC-017197](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L338), [TC-017198](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L339), [TC-017199](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L340), [TC-017200](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L341), [TC-017201](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L342), [TC-017204](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L344), [TC-017205](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L345), [TC-017208](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L347), [TC-017209](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L348), [TC-017220](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L356), [TC-017221](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L357), [TC-017224](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L359), [TC-017226](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L361), [TC-017232](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L367), [TC-017234](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L369), [TC-017236](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L371), [TC-017242](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L377), [TC-017244](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L379), [TC-017245](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L380), [TC-017247](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L382), [TC-017248](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L383), [TC-017256](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L391), [TC-017257](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L392), [TC-017259](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L394), [TC-017261](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L396), [TC-017267](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L402), [TC-017269](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L404), [TC-017270](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L405), [TC-017273](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L408), [TC-017274](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L409), [TC-017275](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L410), [TC-017276](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L411), [TC-017277](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L412), [TC-017279](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L414), [TC-017280](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L415), [TC-017281](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L416), [TC-017282](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L417), [TC-017284](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L419), [TC-017285](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L420), [TC-017286](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L421), [TC-017287](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L422), [TC-017289](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L424), [TC-017290](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L425), [TC-017291](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L426), [TC-017292](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L427), [TC-017293](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L428), [TC-017294](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L429), [TC-017295](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L430), [TC-017296](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L431), [TC-017297](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L432), [TC-017298](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L433), [TC-017299](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L434), [TC-017301](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L436), [TC-017302](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L437), [TC-017303](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L438), [TC-017304](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L439), [TC-017305](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L440), [TC-017306](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L441), [TC-017307](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L442), [TC-017308](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L443), [TC-017309](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L444), [TC-017311](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L446), [TC-017312](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L447), [TC-017313](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L448), [TC-017314](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L449), [TC-017315](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L450), [TC-017316](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L451), [TC-017317](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L452), [TC-017318](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L453), [TC-017319](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L454), [TC-017321](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L456), [TC-017322](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L457), [TC-017323](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L458), [TC-017324](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L459), [TC-017326](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L460), [TC-017327](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L461) and 12 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-016817](#tc-016817) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-016817.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step1.purchase.json), [TD-TC-016817.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step2.reversal.json) |
| [TC-016873](#tc-016873) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L46)) | `needs_client_input` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-016873.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016873.step1.purchase.json), [TD-TC-016873.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016873.step2.reversal.json) |
| [TC-017336](#tc-017336) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L468)) | `needs_client_input` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Partial Approval Indicator omitted → declined | Required field Partial Approval Indicator omitted | [TD-TC-017336.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017336.json) |
| [TC-017050](#tc-017050) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L201)) | `requires_review` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-017050.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step1.auth-only.json), [TD-TC-017050.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step2.completion.json), [TD-TC-017050.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step3.totals.json) |
| [TC-017071](#tc-017071) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L221)) | `requires_review` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-017071.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step1.auth-only.json), [TD-TC-017071.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step2.completion.json), [TD-TC-017071.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step3.totals.json) |
| [TC-016844](#tc-016844) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L22)) | `blocked_verification` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | Valid flow: Purchase/Capture partly paid -> remaining balance on a second card (split payment) | [TD-TC-016844.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step1.purchase.json), [TD-TC-016844.step2.split-tender.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step2.split-tender.json) |
| [TC-016884](#tc-016884) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L56)) | `blocked_verification` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | Valid flow: Purchase/Capture partly paid -> remaining balance on a second card (split payment) | [TD-TC-016884.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016884.step1.purchase.json), [TD-TC-016884.step2.split-tender.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016884.step2.split-tender.json) |
| [TC-017051](#tc-017051) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L202)) | `requires_review` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-017051.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017051.step1.auth-only.json), [TD-TC-017051.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017051.step2.totals.json) |
| [TC-016833](#tc-016833) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L13)) | `needs_client_input` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-016833.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016833.step1.purchase.json), [TD-TC-016833.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016833.step2.reversal.json) |
| [TC-017164](#tc-017164) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L309)) | `requires_review` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-017164.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017164.step1.return.json), [TD-TC-017164.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017164.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-016817 | 1 | [TD-TC-016817.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0629` | Card Discretionary Block Data is not valid |
| TC-016873 | 1 | [TD-TC-016873.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016873.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1031` | Card Discretionary Block Data is not valid |
| TC-017336 | 1 | [TD-TC-017336.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017336.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0532` | Card Discretionary Block Data is not valid |
| TC-017050 | 1 | [TD-TC-017050.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0327` | Card Discretionary Block Data is not valid |
| TC-017071 | 1 | [TD-TC-017071.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0129` | Card Discretionary Block Data is not valid |
| TC-016844 | 1 | [TD-TC-016844.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0928` | Card Discretionary Block Data is not valid |
| TC-016844 | 2 | [TD-TC-016844.step2.split-tender.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step2.split-tender.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0928` | Card Discretionary Block Data is not valid |
| TC-016884 | 1 | [TD-TC-016884.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016884.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0931` | Card Discretionary Block Data is not valid |
| TC-016884 | 2 | [TD-TC-016884.step2.split-tender.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016884.step2.split-tender.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0931` | Card Discretionary Block Data is not valid |
| TC-017051 | 1 | [TD-TC-017051.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017051.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0429` | Card Discretionary Block Data is not valid |
| TC-016833 | 1 | [TD-TC-016833.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016833.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0131` | Card Discretionary Block Data is not valid |
| TC-017164 | 1 | [TD-TC-017164.step1.return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017164.step1.return.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `1027` | Card Discretionary Block Data is not valid |

### Expected behavior

- `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.

### Why this is a defect

- '0629' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.

**BA explanation:** "Table 005 says the card was read (chip or magnetic stripe), so ATL105 expects the track data after the '=' (expiry YYMM, service code, discretionary data). The request sends only a 4-digit MMYY expiry, as for a keyed card - the message contradicts itself."

### Acceptance criteria

- A read card sends its Track 2 (equivalent) data after the '=' in Card Discretionary Block Data, or the test uses a keyed entry mode when only the expiry is known.

**Specification reference (ATL105, word for word):**

- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.371 (printed 13-31): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." ([ATL105 text line 21712](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21712))
- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.371 (printed 13-31): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ([ATL105 text line 21710](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21710))

**Test data excerpt - [TC-016817](#tc-016817), step 1, `TD-TC-016817.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 7
"SegmentLength": "072",
// expected
"SegmentLength": "072",  // D-13/I-01: recalculate: 055 + length of the track data + length of the real Terminal Identifier
// actual - line 15
"CardDiscretionaryBlockData": "0629",
// expected
"CardDiscretionaryBlockData": "<Track 2 data after '=': 2906 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 2906 (YYMM), service code, discretionary data - from the client's test card
```

<a id="d4"></a>

## Defect 4: Totals Request does not match the transactions of the flow

**Priority:** High · **Kind:** Test data defect · **Test cases:** 3 shown (17 in the run) · **Defect id:** D-01 (also in 27-11 (28 test cases))

<details><summary>All 17 test cases of the run with this defect (click to expand)</summary>

[TC-017050](#tc-017050), [TC-017051](#tc-017051), [TC-017071](#tc-017071), [TC-017072](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L222), [TC-017092](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L241), [TC-017093](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L242), [TC-017113](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L261), [TC-017114](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L262), [TC-017134](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L281), [TC-017135](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L282), [TC-017149](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L295), [TC-017150](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L296), [TC-017163](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L308), [TC-017173](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L317), [TC-017182](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L325), [TC-017191](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L333), [TC-017200](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L341)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-017050](#tc-017050) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L201)) | `requires_review` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-017050.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step1.auth-only.json), [TD-TC-017050.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step2.completion.json), [TD-TC-017050.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step3.totals.json) |
| [TC-017071](#tc-017071) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L221)) | `requires_review` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-017071.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step1.auth-only.json), [TD-TC-017071.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step2.completion.json), [TD-TC-017071.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step3.totals.json) |
| [TC-017051](#tc-017051) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L202)) | `requires_review` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-017051.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017051.step1.auth-only.json), [TD-TC-017051.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017051.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-017050 | 3 | [TD-TC-017050.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-017071 | 3 | [TD-TC-017071.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-017051 | 2 | [TD-TC-017051.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017051.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00001500, grand total 00000000` | The totals do not match the transactions of the flow |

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

**Test data excerpt - [TC-017050](#tc-017050), step 3, `TD-TC-017050.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d5"></a>

## Defect 5: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready

**Priority:** High · **Kind:** Awaiting client input / run-time value · **Test cases:** 11 shown (475 in the run) · **Defect id:** I-01 (also in 27-11 (838 test cases))

<details><summary>All 475 test cases of the run with this defect (click to expand)</summary>

[TC-016817](#tc-016817), [TC-016818](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L2), [TC-016820](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L3), [TC-016821](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L4), [TC-016822](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L5), [TC-016823](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L6), [TC-016824](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L7), [TC-016826](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L8), [TC-016827](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L9), [TC-016828](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L10), [TC-016829](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L11), [TC-016832](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L12), [TC-016833](#tc-016833), [TC-016834](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L14), [TC-016835](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L15), [TC-016836](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L16), [TC-016838](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L17), [TC-016839](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L18), [TC-016841](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L19), [TC-016842](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L20), [TC-016843](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L21), [TC-016844](#tc-016844), [TC-016845](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L23), [TC-016846](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L24), [TC-016847](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L25), [TC-016848](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L26), [TC-016849](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L27), [TC-016850](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L28), [TC-016851](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L29), [TC-016852](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L30), [TC-016853](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L31), [TC-016854](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L32), [TC-016855](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L33), [TC-016857](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L34), [TC-016858](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L35), [TC-016859](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L36), [TC-016861](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L37), [TC-016862](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L38), [TC-016863](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L39), [TC-016864](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L40), [TC-016865](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L41), [TC-016867](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L42), [TC-016868](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L43), [TC-016869](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L44), [TC-016870](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L45), [TC-016873](#tc-016873), [TC-016874](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L47), [TC-016875](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L48), [TC-016876](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L49), [TC-016877](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L50), [TC-016879](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L51), [TC-016880](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L52), [TC-016881](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L53), [TC-016882](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L54), [TC-016883](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L55), [TC-016884](#tc-016884), [TC-016885](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L57), [TC-016886](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L58), [TC-016887](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L59), [TC-016888](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L60), [TC-016889](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L61), [TC-016890](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L62), [TC-016891](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L63), [TC-016892](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L64), [TC-016893](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L65), [TC-016894](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L66), [TC-016895](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L67), [TC-016897](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L68), [TC-016898](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L69), [TC-016900](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L70), [TC-016901](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L71), [TC-016902](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L72), [TC-016903](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L73), [TC-016904](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L74), [TC-016906](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L75), [TC-016907](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L76), [TC-016908](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L77), [TC-016909](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L78), [TC-016912](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L79), [TC-016913](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L80), [TC-016914](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L81), [TC-016915](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L82), [TC-016916](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L83), [TC-016918](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L84), [TC-016919](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L85), [TC-016921](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L86), [TC-016922](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L87), [TC-016923](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L88), [TC-016924](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L89), [TC-016925](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L90), [TC-016926](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L91), [TC-016927](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L92), [TC-016928](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L93), [TC-016929](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L94), [TC-016930](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L95), [TC-016931](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L96), [TC-016932](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L97), [TC-016933](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L98), [TC-016934](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L99), [TC-016935](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L100), [TC-016937](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L101), [TC-016938](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L102), [TC-016940](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L103), [TC-016941](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L104), [TC-016942](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L105), [TC-016943](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L106), [TC-016944](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L107), [TC-016946](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L108), [TC-016947](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L109), [TC-016948](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L110), [TC-016949](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L111), [TC-016952](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L112), [TC-016953](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L113), [TC-016954](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L114), [TC-016955](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L115), [TC-016956](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L116), [TC-016958](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L117), [TC-016959](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L118), [TC-016960](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L119), [TC-016961](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L120), [TC-016962](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L121), [TC-016963](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L122), [TC-016964](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L123), [TC-016965](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L124), [TC-016966](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L125), [TC-016967](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L126), [TC-016968](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L127), [TC-016969](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L128), [TC-016970](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L129), [TC-016971](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L130), [TC-016972](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L131), [TC-016973](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L132), [TC-016974](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L133), [TC-016976](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L134), [TC-016977](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L135), [TC-016979](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L136), [TC-016980](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L137), [TC-016981](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L138), [TC-016982](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L139), [TC-016983](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L140), [TC-016985](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L141), [TC-016986](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L142), [TC-016987](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L143), [TC-016988](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L144), [TC-016991](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L145), [TC-016992](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L146), [TC-016993](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L147), [TC-016994](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L148), [TC-016995](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L149), [TC-016997](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L150), [TC-016998](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L151), [TC-016999](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L152), [TC-017000](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L153), [TC-017001](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L154), [TC-017002](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L155), [TC-017003](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L156), [TC-017004](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L157), [TC-017005](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L158), [TC-017006](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L159), [TC-017007](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L160), [TC-017008](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L161), [TC-017009](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L162), [TC-017010](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L163), [TC-017011](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L164), [TC-017012](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L165), [TC-017013](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L166), [TC-017015](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L167), [TC-017016](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L168), [TC-017017](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L169), [TC-017018](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L170), [TC-017019](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L171), [TC-017020](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L172), [TC-017021](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L173), [TC-017022](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L174), [TC-017023](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L175), [TC-017024](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L176), [TC-017025](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L177), [TC-017026](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L178), [TC-017027](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L179), [TC-017028](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L180), [TC-017029](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L181), [TC-017031](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L182), [TC-017032](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L183), [TC-017033](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L184), [TC-017034](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L185), [TC-017035](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L186), [TC-017036](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L187), [TC-017037](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L188), [TC-017038](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L189), [TC-017039](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L190), [TC-017040](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L191), [TC-017041](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L192), [TC-017042](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L193), [TC-017043](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L194), [TC-017044](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L195), [TC-017045](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L196), [TC-017046](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L197), [TC-017047](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L198), [TC-017048](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L199), [TC-017049](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L200), [TC-017050](#tc-017050), [TC-017051](#tc-017051), [TC-017053](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L203), [TC-017054](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L204), [TC-017055](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L205), [TC-017056](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L206), [TC-017057](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L207), [TC-017058](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L208), [TC-017059](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L209), [TC-017060](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L210), [TC-017061](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L211), [TC-017062](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L212), [TC-017063](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L213), [TC-017064](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L214), [TC-017065](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L215), [TC-017066](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L216), [TC-017067](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L217), [TC-017068](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L218), [TC-017069](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L219), [TC-017070](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L220), [TC-017071](#tc-017071), [TC-017072](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L222), [TC-017074](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L223), [TC-017075](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L224), [TC-017076](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L225), [TC-017077](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L226), [TC-017078](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L227), [TC-017079](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L228), [TC-017080](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L229), [TC-017081](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L230), [TC-017082](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L231), [TC-017083](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L232), [TC-017084](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L233), [TC-017085](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L234), [TC-017086](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L235), [TC-017087](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L236), [TC-017088](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L237), [TC-017089](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L238), [TC-017090](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L239), [TC-017091](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L240), [TC-017092](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L241), [TC-017093](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L242), [TC-017095](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L243), [TC-017096](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L244), [TC-017097](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L245), [TC-017098](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L246), [TC-017099](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L247), [TC-017100](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L248), [TC-017101](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L249), [TC-017102](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L250) and 225 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-016817](#tc-016817) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-016817.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step1.purchase.json), [TD-TC-016817.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step2.reversal.json) |
| [TC-016873](#tc-016873) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L46)) | `needs_client_input` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-016873.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016873.step1.purchase.json), [TD-TC-016873.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016873.step2.reversal.json) |
| [TC-017336](#tc-017336) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L468)) | `needs_client_input` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Partial Approval Indicator omitted → declined | Required field Partial Approval Indicator omitted | [TD-TC-017336.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017336.json) |
| [TC-017050](#tc-017050) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L201)) | `requires_review` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-017050.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step1.auth-only.json), [TD-TC-017050.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step2.completion.json), [TD-TC-017050.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step3.totals.json) |
| [TC-017071](#tc-017071) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L221)) | `requires_review` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-017071.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step1.auth-only.json), [TD-TC-017071.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step2.completion.json), [TD-TC-017071.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step3.totals.json) |
| [TC-016844](#tc-016844) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L22)) | `blocked_verification` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | Valid flow: Purchase/Capture partly paid -> remaining balance on a second card (split payment) | [TD-TC-016844.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step1.purchase.json), [TD-TC-016844.step2.split-tender.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step2.split-tender.json) |
| [TC-016884](#tc-016884) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L56)) | `blocked_verification` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | Valid flow: Purchase/Capture partly paid -> remaining balance on a second card (split payment) | [TD-TC-016884.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016884.step1.purchase.json), [TD-TC-016884.step2.split-tender.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016884.step2.split-tender.json) |
| [TC-017051](#tc-017051) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L202)) | `requires_review` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-017051.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017051.step1.auth-only.json), [TD-TC-017051.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017051.step2.totals.json) |
| [TC-016833](#tc-016833) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L13)) | `needs_client_input` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-016833.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016833.step1.purchase.json), [TD-TC-016833.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016833.step2.reversal.json) |
| [TC-017142](#tc-017142) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L288)) | `requires_review` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm) | Single rule broken: Mail/Phone Authorization Only -> Mail/Phone Purchase with Sequence Number not matching the original -> declined | [TD-TC-017142.step1.moto-auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017142.step1.moto-auth-only.json), [TD-TC-017142.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017142.step2.completion.json) |
| [TC-017164](#tc-017164) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L309)) | `requires_review` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-017164.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017164.step1.return.json), [TD-TC-017164.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017164.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-016817 | - | [TD-TC-016817.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step1.purchase.json#L9), [TD-TC-016817.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-016873 | - | [TD-TC-016873.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016873.step1.purchase.json#L9), [TD-TC-016873.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016873.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-017336 | - | [TD-TC-017336.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017336.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-017050 | - | [TD-TC-017050.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step1.auth-only.json#L9), [TD-TC-017050.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-017071 | - | [TD-TC-017071.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step1.auth-only.json#L9), [TD-TC-017071.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-016844 | - | [TD-TC-016844.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step1.purchase.json#L9), [TD-TC-016844.step2.split-tender.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step2.split-tender.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-016884 | - | [TD-TC-016884.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016884.step1.purchase.json#L9), [TD-TC-016884.step2.split-tender.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016884.step2.split-tender.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-017051 | - | [TD-TC-017051.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017051.step1.auth-only.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-016833 | - | [TD-TC-016833.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016833.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-017142 | - | [TD-TC-017142.step1.moto-auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017142.step1.moto-auth-only.json#L9), [TD-TC-017142.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017142.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-017164 | - | [TD-TC-017164.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017164.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |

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

**Test data excerpt - [TC-016817](#tc-016817), step 1, `TD-TC-016817.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 7
"SegmentLength": "072",
// expected
"SegmentLength": "072",  // D-13/I-01: recalculate: 055 + length of the track data + length of the real Terminal Identifier
// actual - line 9
"TerminalIdentifier": "JX41894821001",
// expected
"TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
```

<a id="d6"></a>

## Defect 6: Test data does not meet a rule check written in its own test case

**Priority:** High · **Kind:** Test data defect · **Test cases:** 2 shown (13 in the run) · **Defect id:** D-07 (new in this run (0 test cases in 27-11))

<details><summary>All 13 test cases of the run with this defect (click to expand)</summary>

[TC-016844](#tc-016844), [TC-016884](#tc-016884), [TC-016924](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L89), [TC-016963](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L122), [TC-017002](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L155), [TC-017046](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L197), [TC-017067](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L217), [TC-017088](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L237), [TC-017109](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L257), [TC-017130](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L277), [TC-017298](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L433), [TC-017308](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L443), [TC-017318](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L453)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-016844](#tc-016844) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L22)) | `blocked_verification` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | Valid flow: Purchase/Capture partly paid -> remaining balance on a second card (split payment) | [TD-TC-016844.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step1.purchase.json), [TD-TC-016844.step2.split-tender.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step2.split-tender.json) |
| [TC-016884](#tc-016884) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L56)) | `blocked_verification` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | Valid flow: Purchase/Capture partly paid -> remaining balance on a second card (split payment) | [TD-TC-016884.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016884.step1.purchase.json), [TD-TC-016884.step2.split-tender.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016884.step2.split-tender.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-016844 | 2 | test case record [test_cases.jsonl line 22](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L22) → `rule_checks SPLIT-TENDER-CARD-B (step 2)` | `rule_checks SPLIT-TENDER-CARD-B (step 2)` = `null` | Test data does not meet the test case's own rule check SPLIT-TENDER-CARD-B |
| TC-016884 | 2 | test case record [test_cases.jsonl line 56](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L56) → `rule_checks SPLIT-TENDER-CARD-B (step 2)` | `rule_checks SPLIT-TENDER-CARD-B (step 2)` = `null` | Test data does not meet the test case's own rule check SPLIT-TENDER-CARD-B |

### Expected behavior

- Correct the test data (or the rule check) so that the assertion holds.

### Why this is a defect

- The test case asserts 'split tender: a different form of payment pays the remaining balance (p.84, p.87)' (value_differs_from_step, expect hold), but in the test data: Account Number step 2 '5533053771255365' vs step 1 '5533053771255365'.

### Acceptance criteria

- Correct the test data (or the rule check) so that the test case's own assertion holds.

<a id="d7"></a>

## Defect 7: Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)

**Priority:** High · **Kind:** Test data defect · **Test cases:** 1 shown (6 in the run) · **Defect id:** D-11 (also in 27-11 (11 test cases))

<details><summary>All 6 test cases of the run with this defect (click to expand)</summary>

[TC-017051](#tc-017051), [TC-017072](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L222), [TC-017093](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L242), [TC-017114](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L262), [TC-017135](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L282), [TC-017150](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L296)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-017051](#tc-017051) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L202)) | `requires_review` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-017051.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017051.step1.auth-only.json), [TD-TC-017051.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017051.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-017051 | 2 | [TD-TC-017051.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017051.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `AO  ` | Card Label (Totals) is not valid |

### Expected behavior

- A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.

### Why this is a defect

- 'AO  ' is not the CC bucket of a MasterCard Credit card.

### Acceptance criteria

- Correct the value as stated in the finding.

**Specification reference (ATL105, word for word):**

- Element 13 Card Label (Chapter 13), PDF p.372 (printed 13-32): "Fixed length of four alphanumeric characters; left-aligned and space-filled" ([ATL105 text line 21792](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21792))
- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))

**Test data excerpt - [TC-017051](#tc-017051), step 2, `TD-TC-017051.step2.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 20
"CardLabel": "AO  ",
// expected
"CardLabel": "AO  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
```

<a id="d8"></a>

## Defect 8: 'Different terminal' negative tests use a terminal BUYPASS does not know

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (30 in the run) · **Defect id:** C-07 (also in 27-11 (49 test cases))

<details><summary>All 30 test cases of the run with this defect (click to expand)</summary>

[TC-016833](#tc-016833), [TC-016835](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L15), [TC-016874](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L47), [TC-016876](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L49), [TC-016913](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L80), [TC-016915](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L82), [TC-016953](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L113), [TC-016955](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L115), [TC-016992](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L146), [TC-016994](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L148), [TC-017019](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L171), [TC-017021](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L173), [TC-017036](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L187), [TC-017038](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L189), [TC-017057](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L207), [TC-017059](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L209), [TC-017078](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L227), [TC-017080](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L229), [TC-017099](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L247), [TC-017101](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L249), [TC-017120](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L267), [TC-017122](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L269), [TC-017141](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L287), [TC-017143](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L289), [TC-017160](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L305), [TC-017170](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L314), [TC-017179](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L322), [TC-017188](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L330), [TC-017197](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L338), [TC-017341](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L473)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-016833](#tc-016833) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L13)) | `needs_client_input` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-016833.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016833.step1.purchase.json), [TD-TC-016833.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016833.step2.reversal.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-016833 | 2 | [TD-TC-016833.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016833.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821002` | The 'different terminal' is a generated value not set up at BUYPASS |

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

**Test data excerpt - [TC-016833](#tc-016833), step 2, `TD-TC-016833.step2.reversal.json` (selected fields, actual then expected):**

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

<a id="d9"></a>

## Defect 9: Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (5 in the run) · **Defect id:** S-05 (also in 27-11 (10 test cases))

<details><summary>All 5 test cases of the run with this defect (click to expand)</summary>

[TC-017142](#tc-017142), [TC-017143](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L289), [TC-017145](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L291), [TC-017149](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L295), [TC-017152](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L297)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-017142](#tc-017142) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L288)) | `requires_review` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm) | Single rule broken: Mail/Phone Authorization Only -> Mail/Phone Purchase with Sequence Number not matching the original -> declined | [TD-TC-017142.step1.moto-auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017142.step1.moto-auth-only.json), [TD-TC-017142.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017142.step2.completion.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-017142 | 2 | [TD-TC-017142.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017142.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `6020` | Completion of a Mail/Phone Authorization Only: Transaction Type to confirm |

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

**Test data excerpt - [TC-017142](#tc-017142), step 2, `TD-TC-017142.step2.completion.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // S-05: Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0.
```

<a id="d10"></a>

## Defect 10: Expected Response Code not stated for a step, or several codes accepted

**Priority:** Medium · **Kind:** Test case issue to correct · **Test cases:** 2 shown (175 in the run) · **Defect id:** C-04 (also in 27-11 (299 test cases))

<details><summary>All 175 test cases of the run with this defect (click to expand)</summary>

[TC-016817](#tc-016817), [TC-016841](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L19), [TC-016842](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L20), [TC-016843](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L21), [TC-016845](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L23), [TC-016847](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L25), [TC-016848](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L26), [TC-016849](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L27), [TC-016850](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L28), [TC-016851](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L29), [TC-016858](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L35), [TC-016881](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L53), [TC-016882](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L54), [TC-016883](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L55), [TC-016885](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L57), [TC-016887](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L59), [TC-016888](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L60), [TC-016889](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L61), [TC-016890](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L62), [TC-016891](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L63), [TC-016921](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L86), [TC-016922](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L87), [TC-016923](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L88), [TC-016925](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L90), [TC-016927](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L92), [TC-016928](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L93), [TC-016929](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L94), [TC-016930](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L95), [TC-016931](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L96), [TC-016960](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L119), [TC-016961](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L120), [TC-016962](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L121), [TC-016964](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L123), [TC-016966](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L125), [TC-016967](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L126), [TC-016968](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L127), [TC-016969](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L128), [TC-016970](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L129), [TC-016999](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L152), [TC-017000](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L153), [TC-017001](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L154), [TC-017003](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L156), [TC-017005](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L158), [TC-017006](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L159), [TC-017007](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L160), [TC-017008](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L161), [TC-017009](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L162), [TC-017016](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L168), [TC-017023](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L175), [TC-017024](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L176), [TC-017025](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L177), [TC-017026](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L178), [TC-017027](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L179), [TC-017028](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L180), [TC-017032](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L183), [TC-017039](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L190), [TC-017041](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L192), [TC-017042](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L193), [TC-017045](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L196), [TC-017047](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L198), [TC-017048](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L199), [TC-017049](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L200), [TC-017060](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L210), [TC-017062](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L212), [TC-017063](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L213), [TC-017066](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L216), [TC-017068](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L218), [TC-017069](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L219), [TC-017070](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L220), [TC-017081](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L230), [TC-017083](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L232), [TC-017084](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L233), [TC-017087](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L236), [TC-017089](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L238), [TC-017090](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L239), [TC-017091](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L240), [TC-017102](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L250), [TC-017104](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L252), [TC-017105](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L253), [TC-017108](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L256), [TC-017110](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L258), [TC-017111](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L259), [TC-017112](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L260), [TC-017123](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L270), [TC-017125](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L272), [TC-017126](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L273), [TC-017129](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L276), [TC-017131](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L278), [TC-017132](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L279), [TC-017133](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L280), [TC-017144](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L290), [TC-017146](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L292), [TC-017147](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L293), [TC-017148](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L294), [TC-017158](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L303), [TC-017159](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L304), [TC-017160](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L305), [TC-017161](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L306), [TC-017162](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L307), [TC-017163](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L308), [TC-017164](#tc-017164), [TC-017167](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L311), [TC-017168](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L312), [TC-017169](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L313), [TC-017170](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L314), [TC-017171](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L315), [TC-017172](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L316), [TC-017173](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L317), [TC-017174](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L318), [TC-017177](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L320), [TC-017178](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L321), [TC-017179](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L322), [TC-017180](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L323), [TC-017181](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L324), [TC-017182](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L325), [TC-017183](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L326), [TC-017186](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L328), [TC-017187](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L329), [TC-017188](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L330), [TC-017189](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L331), [TC-017190](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L332), [TC-017191](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L333), [TC-017192](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L334), [TC-017195](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L336), [TC-017196](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L337), [TC-017197](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L338), [TC-017198](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L339), [TC-017199](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L340), [TC-017200](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L341), [TC-017201](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L342), [TC-017204](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L344), [TC-017205](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L345), [TC-017208](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L347), [TC-017209](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L348), [TC-017212](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L350), [TC-017213](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L351), [TC-017216](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L353), [TC-017217](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L354), [TC-017220](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L356), [TC-017221](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L357), [TC-017245](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L380), [TC-017248](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L383), [TC-017251](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L386), [TC-017254](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L389), [TC-017257](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L392), [TC-017269](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L404), [TC-017270](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L405), [TC-017271](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L406), [TC-017272](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L407), [TC-017273](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L408), [TC-017275](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L410), [TC-017276](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L411), [TC-017280](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L415), [TC-017281](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L416), [TC-017285](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L420), [TC-017286](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L421), [TC-017289](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L424), [TC-017292](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L427), [TC-017294](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L429), [TC-017297](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L432), [TC-017299](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L434), [TC-017302](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L437), [TC-017304](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L439), [TC-017307](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L442), [TC-017309](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L444), [TC-017312](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L447), [TC-017314](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L449), [TC-017317](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L452), [TC-017319](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L454), [TC-017322](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L457), [TC-017323](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L458), [TC-017327](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L461), [TC-017328](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L462), [TC-017332](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L465), [TC-017333](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L466)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-016817](#tc-016817) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-016817.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step1.purchase.json), [TD-TC-016817.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step2.reversal.json) |
| [TC-017164](#tc-017164) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L309)) | `requires_review` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-017164.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017164.step1.return.json), [TD-TC-017164.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017164.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-016817 | - | test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)` | `expected_response.response_code (step 2)` = `null` | The test case accepts several Response Codes instead of one |
| TC-017164 | - | test case record [test_cases.jsonl line 309](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L309) → `step 1 expected_response` | `step 1 expected_response` = `null` | The test case does not state the expected Response Code |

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

## Defect 11: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 11 shown (476 in the run) · **Defect id:** I-12 (also in 27-11 (102 test cases))

<details><summary>All 476 test cases of the run with this defect (click to expand)</summary>

[TC-016817](#tc-016817), [TC-016818](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L2), [TC-016820](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L3), [TC-016821](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L4), [TC-016822](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L5), [TC-016823](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L6), [TC-016824](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L7), [TC-016826](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L8), [TC-016827](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L9), [TC-016828](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L10), [TC-016829](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L11), [TC-016832](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L12), [TC-016833](#tc-016833), [TC-016834](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L14), [TC-016835](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L15), [TC-016836](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L16), [TC-016838](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L17), [TC-016839](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L18), [TC-016841](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L19), [TC-016842](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L20), [TC-016843](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L21), [TC-016844](#tc-016844), [TC-016845](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L23), [TC-016846](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L24), [TC-016847](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L25), [TC-016848](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L26), [TC-016849](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L27), [TC-016850](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L28), [TC-016851](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L29), [TC-016852](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L30), [TC-016853](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L31), [TC-016854](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L32), [TC-016855](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L33), [TC-016857](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L34), [TC-016858](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L35), [TC-016859](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L36), [TC-016861](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L37), [TC-016862](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L38), [TC-016863](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L39), [TC-016864](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L40), [TC-016865](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L41), [TC-016867](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L42), [TC-016868](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L43), [TC-016869](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L44), [TC-016870](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L45), [TC-016873](#tc-016873), [TC-016874](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L47), [TC-016875](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L48), [TC-016876](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L49), [TC-016877](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L50), [TC-016879](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L51), [TC-016880](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L52), [TC-016881](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L53), [TC-016882](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L54), [TC-016883](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L55), [TC-016884](#tc-016884), [TC-016885](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L57), [TC-016886](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L58), [TC-016887](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L59), [TC-016888](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L60), [TC-016889](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L61), [TC-016890](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L62), [TC-016891](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L63), [TC-016892](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L64), [TC-016893](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L65), [TC-016894](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L66), [TC-016895](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L67), [TC-016897](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L68), [TC-016898](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L69), [TC-016900](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L70), [TC-016901](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L71), [TC-016902](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L72), [TC-016903](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L73), [TC-016904](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L74), [TC-016906](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L75), [TC-016907](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L76), [TC-016908](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L77), [TC-016909](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L78), [TC-016912](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L79), [TC-016913](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L80), [TC-016914](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L81), [TC-016915](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L82), [TC-016916](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L83), [TC-016918](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L84), [TC-016919](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L85), [TC-016921](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L86), [TC-016922](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L87), [TC-016923](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L88), [TC-016924](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L89), [TC-016925](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L90), [TC-016926](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L91), [TC-016927](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L92), [TC-016928](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L93), [TC-016929](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L94), [TC-016930](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L95), [TC-016931](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L96), [TC-016932](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L97), [TC-016933](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L98), [TC-016934](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L99), [TC-016935](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L100), [TC-016937](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L101), [TC-016938](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L102), [TC-016940](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L103), [TC-016941](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L104), [TC-016942](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L105), [TC-016943](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L106), [TC-016944](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L107), [TC-016946](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L108), [TC-016947](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L109), [TC-016948](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L110), [TC-016949](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L111), [TC-016952](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L112), [TC-016953](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L113), [TC-016954](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L114), [TC-016955](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L115), [TC-016956](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L116), [TC-016958](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L117), [TC-016959](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L118), [TC-016960](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L119), [TC-016961](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L120), [TC-016962](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L121), [TC-016963](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L122), [TC-016964](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L123), [TC-016965](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L124), [TC-016966](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L125), [TC-016967](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L126), [TC-016968](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L127), [TC-016969](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L128), [TC-016970](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L129), [TC-016971](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L130), [TC-016972](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L131), [TC-016973](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L132), [TC-016974](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L133), [TC-016976](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L134), [TC-016977](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L135), [TC-016979](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L136), [TC-016980](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L137), [TC-016981](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L138), [TC-016982](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L139), [TC-016983](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L140), [TC-016985](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L141), [TC-016986](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L142), [TC-016987](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L143), [TC-016988](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L144), [TC-016991](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L145), [TC-016992](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L146), [TC-016993](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L147), [TC-016994](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L148), [TC-016995](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L149), [TC-016997](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L150), [TC-016998](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L151), [TC-016999](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L152), [TC-017000](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L153), [TC-017001](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L154), [TC-017002](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L155), [TC-017003](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L156), [TC-017004](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L157), [TC-017005](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L158), [TC-017006](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L159), [TC-017007](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L160), [TC-017008](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L161), [TC-017009](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L162), [TC-017010](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L163), [TC-017011](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L164), [TC-017012](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L165), [TC-017013](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L166), [TC-017015](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L167), [TC-017016](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L168), [TC-017017](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L169), [TC-017018](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L170), [TC-017019](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L171), [TC-017020](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L172), [TC-017021](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L173), [TC-017022](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L174), [TC-017023](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L175), [TC-017024](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L176), [TC-017025](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L177), [TC-017026](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L178), [TC-017027](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L179), [TC-017028](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L180), [TC-017029](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L181), [TC-017031](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L182), [TC-017032](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L183), [TC-017033](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L184), [TC-017034](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L185), [TC-017035](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L186), [TC-017036](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L187), [TC-017037](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L188), [TC-017038](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L189), [TC-017039](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L190), [TC-017040](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L191), [TC-017041](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L192), [TC-017042](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L193), [TC-017043](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L194), [TC-017044](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L195), [TC-017045](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L196), [TC-017046](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L197), [TC-017047](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L198), [TC-017048](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L199), [TC-017049](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L200), [TC-017050](#tc-017050), [TC-017051](#tc-017051), [TC-017053](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L203), [TC-017054](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L204), [TC-017055](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L205), [TC-017056](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L206), [TC-017057](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L207), [TC-017058](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L208), [TC-017059](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L209), [TC-017060](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L210), [TC-017061](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L211), [TC-017062](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L212), [TC-017063](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L213), [TC-017064](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L214), [TC-017065](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L215), [TC-017066](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L216), [TC-017067](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L217), [TC-017068](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L218), [TC-017069](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L219), [TC-017070](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L220), [TC-017071](#tc-017071), [TC-017072](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L222), [TC-017074](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L223), [TC-017075](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L224), [TC-017076](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L225), [TC-017077](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L226), [TC-017078](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L227), [TC-017079](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L228), [TC-017080](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L229), [TC-017081](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L230), [TC-017082](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L231), [TC-017083](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L232), [TC-017084](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L233), [TC-017085](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L234), [TC-017086](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L235), [TC-017087](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L236), [TC-017088](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L237), [TC-017089](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L238), [TC-017090](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L239), [TC-017091](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L240), [TC-017092](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L241), [TC-017093](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L242), [TC-017095](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L243), [TC-017096](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L244), [TC-017097](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L245), [TC-017098](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L246), [TC-017099](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L247), [TC-017100](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L248), [TC-017101](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L249), [TC-017102](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L250) and 226 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-016817](#tc-016817) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier | [TD-TC-016817.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step1.purchase.json), [TD-TC-016817.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step2.reversal.json) |
| [TC-016873](#tc-016873) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L46)) | `needs_client_input` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-016873.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016873.step1.purchase.json), [TD-TC-016873.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016873.step2.reversal.json) |
| [TC-017336](#tc-017336) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L468)) | `needs_client_input` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Partial Approval Indicator omitted → declined | Required field Partial Approval Indicator omitted | [TD-TC-017336.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017336.json) |
| [TC-017050](#tc-017050) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L201)) | `requires_review` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-017050.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step1.auth-only.json), [TD-TC-017050.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step2.completion.json), [TD-TC-017050.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step3.totals.json) |
| [TC-017071](#tc-017071) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L221)) | `requires_review` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-017071.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step1.auth-only.json), [TD-TC-017071.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step2.completion.json), [TD-TC-017071.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step3.totals.json) |
| [TC-016844](#tc-016844) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L22)) | `blocked_verification` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | Valid flow: Purchase/Capture partly paid -> remaining balance on a second card (split payment) | [TD-TC-016844.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step1.purchase.json), [TD-TC-016844.step2.split-tender.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step2.split-tender.json) |
| [TC-016884](#tc-016884) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L56)) | `blocked_verification` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | Valid flow: Purchase/Capture partly paid -> remaining balance on a second card (split payment) | [TD-TC-016884.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016884.step1.purchase.json), [TD-TC-016884.step2.split-tender.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016884.step2.split-tender.json) |
| [TC-017051](#tc-017051) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L202)) | `requires_review` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-017051.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017051.step1.auth-only.json), [TD-TC-017051.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017051.step2.totals.json) |
| [TC-016833](#tc-016833) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L13)) | `needs_client_input` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined | [TD-TC-016833.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016833.step1.purchase.json), [TD-TC-016833.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016833.step2.reversal.json) |
| [TC-017142](#tc-017142) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L288)) | `requires_review` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm) | Single rule broken: Mail/Phone Authorization Only -> Mail/Phone Purchase with Sequence Number not matching the original -> declined | [TD-TC-017142.step1.moto-auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017142.step1.moto-auth-only.json), [TD-TC-017142.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017142.step2.completion.json) |
| [TC-017164](#tc-017164) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L309)) | `requires_review` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-017164.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017164.step1.return.json), [TD-TC-017164.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017164.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-016817 | 1 | [TD-TC-016817.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5568560259207989` | Declared stand-in (awaiting_client_value): Account Number |
| TC-016817 | 2 | [TD-TC-016817.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5568560259207989` | Declared stand-in (awaiting_client_value): Account Number |
| TC-016873 | 1 | [TD-TC-016873.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016873.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5562780352032896` | Declared stand-in (awaiting_client_value): Account Number |
| TC-016873 | 2 | [TD-TC-016873.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016873.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5562780352032896` | Declared stand-in (awaiting_client_value): Account Number |
| TC-017336 | 1 | [TD-TC-017336.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017336.json#L14) → `Standard Message Data Segment → AccountNumber` | `5569008859500634` | Declared stand-in (awaiting_client_value): Account Number |
| TC-017050 | 1 | [TD-TC-017050.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `5568872320821429` | Declared stand-in (awaiting_client_value): Account Number |
| TC-017050 | 2 | [TD-TC-017050.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | `5568872320821429` | Declared stand-in (awaiting_client_value): Account Number |
| TC-017071 | 1 | [TD-TC-017071.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `5568881471011276` | Declared stand-in (awaiting_client_value): Account Number |
| TC-017071 | 2 | [TD-TC-017071.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | `5568881471011276` | Declared stand-in (awaiting_client_value): Account Number |
| TC-016844 | 2 | [TD-TC-016844.step2.split-tender.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step2.split-tender.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533053771255365` | Declared stand-in (awaiting_client_value): Account Number |
| TC-016844 | 1 | [TD-TC-016844.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533053771255365` | Declared stand-in (awaiting_client_value): Account Number |
| TC-016844 | 2 | [TD-TC-016844.step2.split-tender.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step2.split-tender.json#L14) → `Standard Message Data Segment → AccountNumber` | `5533053771255365` | Declared stand-in (awaiting_client_value): Account Number |
| TC-016884 | 2 | [TD-TC-016884.step2.split-tender.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016884.step2.split-tender.json#L14) → `Standard Message Data Segment → AccountNumber` | `5532939588194832` | Declared stand-in (awaiting_client_value): Account Number |
| TC-016884 | 1 | [TD-TC-016884.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016884.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5532939588194832` | Declared stand-in (awaiting_client_value): Account Number |
| TC-016884 | 2 | [TD-TC-016884.step2.split-tender.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016884.step2.split-tender.json#L14) → `Standard Message Data Segment → AccountNumber` | `5532939588194832` | Declared stand-in (awaiting_client_value): Account Number |
| TC-017051 | 1 | [TD-TC-017051.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017051.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560973897932306` | Declared stand-in (awaiting_client_value): Account Number |
| TC-016833 | 1 | [TD-TC-016833.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016833.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `5565248816680194` | Declared stand-in (awaiting_client_value): Account Number |
| TC-016833 | 2 | [TD-TC-016833.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016833.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `5565248816680194` | Declared stand-in (awaiting_client_value): Account Number |
| TC-017142 | 1 | [TD-TC-017142.step1.moto-auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017142.step1.moto-auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560921577048521` | Declared stand-in (awaiting_client_value): Account Number |
| TC-017142 | 2 | [TD-TC-017142.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017142.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560921577048521` | Declared stand-in (awaiting_client_value): Account Number |
| TC-017164 | 1 | [TD-TC-017164.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017164.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | `5560881136873969` | Declared stand-in (awaiting_client_value): Account Number |

### Expected behavior

- Client to supply the value; recalculate the segment length when it is filled in.

### Why it matters

- Declared stand-in: test_data_meta/TD-TC-016817.step1.purchase.meta.json lists AccountNumber = '5568560259207989' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5568560259207989'.
- Declared stand-in: test_data_meta/TD-TC-016817.step2.reversal.meta.json lists AccountNumber = '5568560259207989' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5568560259207989'.
- Declared stand-in: test_data_meta/TD-TC-017336.meta.json lists AccountNumber = '5569008859500634' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5569008859500634'.
- Declared stand-in: test_data_meta/TD-TC-017050.step1.auth-only.meta.json lists AccountNumber = '5568872320821429' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5568872320821429'.
- Declared stand-in: test_data_meta/TD-TC-017050.step2.completion.meta.json lists AccountNumber = '5568872320821429' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5568872320821429'.
- Declared stand-in: test_data_meta/TD-TC-016844.step2.split-tender.meta.json lists AccountNumber = '5533053771255365' as awaiting_client_value. The validator reported D-11 LINK_ACCOUNTNUMBER: Step 2: a different card pays the remaining balance - check failed - Step 2 has '5533053771255365' and step 1 has '5533053771255365'.
- Declared stand-in: test_data_meta/TD-TC-016844.step2.split-tender.meta.json lists AccountNumber = '5533053771255365' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5533053771255365'.
- Declared stand-in: test_data_meta/TD-TC-017142.step1.moto-auth-only.meta.json lists AccountNumber = '5560921577048521' as awaiting_client_value. The validator reported D-09 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560921577048521'.
- Declared stand-in: test_data_meta/TD-TC-017164.step1.return.meta.json lists AccountNumber = '5560881136873969' as awaiting_client_value. The validator reported D-06 X_TD_DIFFERS_FROM_TC: Account Number is sent although the test case omits it - The test case leaves Account Number out (method awaiting_client_value), but the file sends '5560881136873969'.

### Acceptance criteria

- Client to supply the value; recalculate the segment length when it is filled in.

**Specification reference (ATL105, word for word):**

- Section 10.1.2.1 Partial Approval Transaction, PDF p.84 (printed 10-5): "Approved Amount (Element No. 6) contains the approved partial amount, and the POS device must prompt for payment of the remaining balance due on the sale." ([ATL105 text line 4138](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4138))

**Test data excerpt - [TC-016817](#tc-016817), step 1, `TD-TC-016817.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 14
"AccountNumber": "5568560259207989",
// expected
"AccountNumber": "5568560259207989",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d12"></a>

## Defect 12: Totals Request device versions are generated placeholders

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 4 shown (45 in the run) · **Defect id:** I-05 (also in 27-11 (74 test cases))

<details><summary>All 45 test cases of the run with this defect (click to expand)</summary>

[TC-016851](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L29), [TC-016852](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L30), [TC-016891](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L63), [TC-016892](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L64), [TC-016931](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L96), [TC-016932](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L97), [TC-016970](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L129), [TC-016971](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L130), [TC-017009](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L162), [TC-017010](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L163), [TC-017028](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L180), [TC-017029](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L181), [TC-017049](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L200), [TC-017050](#tc-017050), [TC-017051](#tc-017051), [TC-017070](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L220), [TC-017071](#tc-017071), [TC-017072](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L222), [TC-017091](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L240), [TC-017092](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L241), [TC-017093](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L242), [TC-017112](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L260), [TC-017113](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L261), [TC-017114](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L262), [TC-017133](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L280), [TC-017134](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L281), [TC-017135](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L282), [TC-017148](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L294), [TC-017149](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L295), [TC-017150](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L296), [TC-017163](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L308), [TC-017164](#tc-017164), [TC-017173](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L317), [TC-017174](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L318), [TC-017182](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L325), [TC-017183](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L326), [TC-017191](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L333), [TC-017192](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L334), [TC-017200](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L341), [TC-017201](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L342), [TC-017205](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L345), [TC-017209](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L348), [TC-017213](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L351), [TC-017217](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L354), [TC-017221](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L357)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-017050](#tc-017050) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L201)) | `requires_review` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-017050.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step1.auth-only.json), [TD-TC-017050.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step2.completion.json), [TD-TC-017050.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step3.totals.json) |
| [TC-017071](#tc-017071) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L221)) | `requires_review` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-017071.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step1.auth-only.json), [TD-TC-017071.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step2.completion.json), [TD-TC-017071.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step3.totals.json) |
| [TC-017051](#tc-017051) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L202)) | `requires_review` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved | Running total / state: Authorization Only approved -> Totals Request | [TD-TC-017051.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017051.step1.auth-only.json), [TD-TC-017051.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017051.step2.totals.json) |
| [TC-017164](#tc-017164) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L309)) | `requires_review` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-017164.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017164.step1.return.json), [TD-TC-017164.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017164.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-017050 | 3 | [TD-TC-017050.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step3.totals.json#L5) → `Totals Data Segment` | `DEOUTCY3, BV55161D, 20D7Y5IG` | The device version fields of the Totals Request are generated values |
| TC-017071 | 3 | [TD-TC-017071.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step3.totals.json#L5) → `Totals Data Segment` | `DUQZDYB3, UGJ973C8, TJ3YQDQ5` | The device version fields of the Totals Request are generated values |
| TC-017051 | 2 | [TD-TC-017051.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017051.step2.totals.json#L5) → `Totals Data Segment` | `A0FFLO1Y, TCW7AE44, 5F7XD1BQ` | The device version fields of the Totals Request are generated values |
| TC-017164 | 2 | [TD-TC-017164.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017164.step2.totals.json#L5) → `Totals Data Segment` | `BN47VC8Q, U65LG14P, ZOPIMIGI` | The device version fields of the Totals Request are generated values |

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

**Test data excerpt - [TC-017050](#tc-017050), step 3, `TD-TC-017050.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d13"></a>

## Defect 13: Totals: Authorization Only (AO) bucket after the flow

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 2 shown (6 in the run) · **Defect id:** S-02 (also in 27-11 (10 test cases))

<details><summary>All 6 test cases of the run with this defect (click to expand)</summary>

[TC-017050](#tc-017050), [TC-017071](#tc-017071), [TC-017092](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L241), [TC-017113](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L261), [TC-017134](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L281), [TC-017149](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L295)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-017050](#tc-017050) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L201)) | `requires_review` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-017050.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step1.auth-only.json), [TD-TC-017050.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step2.completion.json), [TD-TC-017050.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step3.totals.json) |
| [TC-017071](#tc-017071) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L221)) | `requires_review` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-017071.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step1.auth-only.json), [TD-TC-017071.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step2.completion.json), [TD-TC-017071.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-017050 | 3 | [TD-TC-017050.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step3.totals.json#L5) → `Totals Data Segment` | `CC  ` | The Authorization Only step has no AO bucket in the totals |
| TC-017071 | 3 | [TD-TC-017071.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step3.totals.json#L5) → `Totals Data Segment` | `CC  ` | The Authorization Only step has no AO bucket in the totals |

### Expected behavior

- Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.

### Why it matters

- Section 12.6 lists Preauthorization (AO) as bucket 4, and the grand total leaves the AO bucket out. This flow has an approved Authorization Only, but only the CC bucket is sent. ATL105 says cancellations subtract from the AO bucket; it does not say whether a completed authorization stays in it.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" ([ATL105 text line 3719](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3719))

**Test data excerpt - [TC-017050](#tc-017050), step 3, `TD-TC-017050.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d14"></a>

## Defect 14: Other points to confirm

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 2 shown (26 in the run) · **Defect id:** S-05 (also in 27-11 (76 test cases))

<details><summary>All 26 test cases of the run with this defect (click to expand)</summary>

[TC-016843](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L21), [TC-016844](#tc-016844), [TC-016883](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L55), [TC-016884](#tc-016884), [TC-016923](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L88), [TC-016924](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L89), [TC-016962](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L121), [TC-016963](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L122), [TC-017001](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L154), [TC-017002](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L155), [TC-017045](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L196), [TC-017046](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L197), [TC-017066](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L216), [TC-017067](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L217), [TC-017087](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L236), [TC-017088](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L237), [TC-017108](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L256), [TC-017109](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L257), [TC-017129](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L276), [TC-017130](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L277), [TC-017297](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L432), [TC-017298](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L433), [TC-017307](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L442), [TC-017308](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L443), [TC-017317](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L452), [TC-017318](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L453)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-016844](#tc-016844) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L22)) | `blocked_verification` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | Valid flow: Purchase/Capture partly paid -> remaining balance on a second card (split payment) | [TD-TC-016844.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step1.purchase.json), [TD-TC-016844.step2.split-tender.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step2.split-tender.json) |
| [TC-016884](#tc-016884) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L56)) | `blocked_verification` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | Valid flow: Purchase/Capture partly paid -> remaining balance on a second card (split payment) | [TD-TC-016884.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016884.step1.purchase.json), [TD-TC-016884.step2.split-tender.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016884.step2.split-tender.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-016844 | 1 | test case record [test_cases.jsonl line 22](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L22) → `step 1 expected Response Code` | `step 1 expected Response Code` = `null` | Step 1 needs a partial-approval test card |
| TC-016884 | 1 | test case record [test_cases.jsonl line 56](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L56) → `step 1 expected Response Code` | `step 1 expected Response Code` = `null` | Step 1 needs a partial-approval test card |

### Expected behavior

- Client to supply a partial-approval test card or simulator trigger (the test case is already 'needs_client_input').

### Why it matters

- Step 1 expects Response Code F (partial approval). BUYPASS returns F only when Partial Approval Indicator 1 is sent and the network approves less than the $15.00 requested, so the test needs a card whose available balance is below $15.00.

### Acceptance criteria

- Confirm with BUYPASS / SME.

**Specification reference (ATL105, word for word):**

- Section 10.1.2.1 Partial Approval Transaction, PDF p.84 (printed 10-5): "This information is returned when a Partial Approval Indicator value of 1 is sent in Partial Approval Indicator (Element No. 121)." ([ATL105 text line 4134](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4134))
- Element 83 Response Code (Chapter 13), PDF p.404 (printed 13-64): "F Approved—Partial approval" ([ATL105 text line 23231](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L23231))
- Element 121 Partial Approval Indicator (Chapter 13), PDF p.440 (printed 13-100): "the network can approve an amount that is less than the amount in the Authorization request" ([ATL105 text line 24866](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L24866))

<a id="d15"></a>

## Defect 15: Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (5 in the run) · **Defect id:** S-06 (also in 27-11 (8 test cases))

<details><summary>All 5 test cases of the run with this defect (click to expand)</summary>

[TC-017164](#tc-017164), [TC-017174](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L318), [TC-017183](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L326), [TC-017192](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L334), [TC-017201](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L342)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-017164](#tc-017164) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L309)) | `requires_review` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-017164.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017164.step1.return.json), [TD-TC-017164.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017164.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-017164 | 2 | [TD-TC-017164.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017164.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

### Why it matters

- Section 9.2: a Merchandise Return increases the count and decreases the dollar amount, so the card bucket nets to count 00001 and amount -$15.00. Card Type Total Amount (Element 15) is a fixed-length unsigned 8-digit amount and ATL105 does not say how a negative net amount is sent; the file sends 00000000.

### Acceptance criteria

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places" ([ATL105 text line 21868](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21868))

**Test data excerpt - [TC-017164](#tc-017164), step 2, `TD-TC-017164.step2.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; S-06: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
```

<a id="d16"></a>

## Defect 16: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Priority:** Low · **Kind:** Citation issue · **Test cases:** 3 shown (55 in the run) · **Defect id:** Q-03, Q-04 (also in 27-11 (95 test cases))

<details><summary>All 55 test cases of the run with this defect (click to expand)</summary>

[TC-016818](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L2), [TC-016826](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L8), [TC-016836](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L16), [TC-016843](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L21), [TC-016844](#tc-016844), [TC-016848](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L26), [TC-016859](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L36), [TC-016867](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L42), [TC-016877](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L50), [TC-016883](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L55), [TC-016884](#tc-016884), [TC-016888](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L60), [TC-016898](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L69), [TC-016906](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L75), [TC-016916](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L83), [TC-016923](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L88), [TC-016924](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L89), [TC-016928](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L93), [TC-016938](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L102), [TC-016946](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L108), [TC-016956](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L116), [TC-016962](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L121), [TC-016963](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L122), [TC-016967](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L126), [TC-016977](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L135), [TC-016985](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L141), [TC-016995](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L149), [TC-017001](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L154), [TC-017002](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L155), [TC-017006](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L159), [TC-017045](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L196), [TC-017046](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L197), [TC-017066](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L216), [TC-017067](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L217), [TC-017087](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L236), [TC-017088](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L237), [TC-017108](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L256), [TC-017109](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L257), [TC-017129](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L276), [TC-017130](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L277), [TC-017297](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L432), [TC-017298](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L433), [TC-017307](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L442), [TC-017308](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L443), [TC-017317](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L452), [TC-017318](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L453), [TC-017336](#tc-017336), [TC-017337](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L469), [TC-017338](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L470), [TC-017339](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L471), [TC-017340](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L472), [TC-017341](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L473), [TC-017342](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L474), [TC-017344](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L475), [TC-017346](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L476)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-017336](#tc-017336) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L468)) | `needs_client_input` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Partial Approval Indicator omitted → declined | Required field Partial Approval Indicator omitted | [TD-TC-017336.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017336.json) |
| [TC-016844](#tc-016844) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L22)) | `blocked_verification` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | Valid flow: Purchase/Capture partly paid -> remaining balance on a second card (split payment) | [TD-TC-016844.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step1.purchase.json), [TD-TC-016844.step2.split-tender.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step2.split-tender.json) |
| [TC-016884](#tc-016884) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L56)) | `blocked_verification` | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | Valid flow: Purchase/Capture partly paid -> remaining balance on a second card (split payment) | [TD-TC-016884.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016884.step1.purchase.json), [TD-TC-016884.step2.split-tender.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016884.step2.split-tender.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-017336 | - | test case record [test_cases.jsonl line 468](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L468) → `spec_basis[3]` | `spec_basis[3]` = `p.440: "Partial Approval Indicator: N max 1"` | The quote cited for p.440 is not word-for-word in ATL105 |
| TC-016844 | - | test case record [test_cases.jsonl line 22](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L22) → `spec_basis[1]` | `spec_basis[1]` = p.87: "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." | The quote cited for p.87 comes from an unrelated section |
| TC-016884 | - | test case record [test_cases.jsonl line 56](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L56) → `spec_basis[1]` | `spec_basis[1]` = p.87: "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." | The quote cited for p.87 comes from an unrelated section |

### Expected behavior

- Quote the text exactly as it appears: "This value indicates that the Merchant supports credit/debit/fleet Partial Approval transactions.".
- Cite Section 10.1.2.1 Partial Approval Transaction, PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card.

### Why it matters

- The test case quotes "Partial Approval Indicator: N max 1" for p.440. Not word-for-word: all its words are on the cited page, but not in this form.
- The quote is word-for-word, but it comes from Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service), PDF p.87 (printed 10-8); that section is about FSA/HRA healthcare benefit cards.

**BA explanation:** "Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule."

### Acceptance criteria

- Every spec_basis quote is ATL105 text, word for word, on the cited page and about this transaction.

**Specification reference (ATL105, word for word):**

- Element 121 Partial Approval Indicator (Chapter 13), PDF p.440 (printed 13-100): "This value indicates that the Merchant supports credit/debit/fleet Partial Approval transactions." ([ATL105 text line 24861](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L24861))
- Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service), PDF p.87 (printed 10-8): "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." ([ATL105 text line 4272](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4272))
- Section 10.1.2.1 Partial Approval Transaction, PDF p.84 (printed 10-5): "Approved Amount (Element No. 6) contains the approved partial amount, and the POS device must prompt for payment of the remaining balance due on the sale." ([ATL105 text line 4138](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4138))

<a id="not-defects"></a>

## Not defects (shown so they are not raised again)

One row per kind of finding with its first example; each test case section below lists its own.

| Kind | Finding (first example) | Test cases | Actual | Where | Why it is correct |
|---|---|---|---|---|---|
| Information | Join Account Number and expiry with '=' in the wire message | [TC-016817](#tc-016817), [TC-016873](#tc-016873), [TC-017050](#tc-017050), [TC-017071](#tc-017071), [TC-016833](#tc-016833), [TC-017142](#tc-017142) | `5568560259207989 / 0629` | [TD-TC-016817.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step2.reversal.json#L14), [TD-TC-016817.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5568560259207989=0629. No change in the test data. |
| Intended violation of a negative test (correct) | Step 2: same sequence number as the original - check failed | [TC-016873](#tc-016873), [TC-017142](#tc-017142) | `000002` | [TD-TC-016873.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016873.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `168731`). |
| Intended violation of a negative test (correct) | Partial Approval Indicator is empty | [TC-017336](#tc-017336) | `(empty)` | [TD-TC-017336.json line 25](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017336.json#L25) → `Standard Message Data Segment → PartialApprovalIndicator` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Partial Approval Indicator.`). |
| AI validator rule not applicable - value checked and correct | Card Discretionary Block Data is not valid | [TC-017050](#tc-017050), [TC-017071](#tc-017071), [TC-017142](#tc-017142) | `0327` | [TD-TC-017050.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | This step completes the Authorization Only of step 1 (preauthorized Purchase/Capture). Credit completions send Account Number = YYMM (Section 10.1.8.2), which is what the file has; the AI rule treated the step as a new purchase. |
| Intended violation of a negative test (correct) | Step 2: same terminal as the original - check failed | [TC-016833](#tc-016833) | `JX41894821002` | [TD-TC-016833.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016833.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `JX41894821001`). |

<a id="test-data"></a>

## Test data - actual and expected, per test case

For each test case: its findings (actual value, where it is, what it should be), the test data as delivered (click to expand) and the expected test data - the same file with every change; each changed line ends with a `//` comment naming the defect id. Values in `<...>` must come from the client, BUYPASS or the previous response.

<a id="tc-016817"></a>

### TC-016817 (BR14_TS1_TC1) - Happy path: Purchase/Capture (returns Universal Unique Identifier) -> Purchase Reversal sending Table 029 Universal Unique Identifier

**Test name:** BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8020` (Purchase reversal), expected Response Code 0/2.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L1) · **Every field against ATL105:** [Result_MD_Folder/TC-016817.md](Result_MD_Folder/TC-016817.md) · **Step-by-step guide:** [TC-016817-Manual-Validation.md](Manual%20Validation/TC-016817-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `0629` | [TD-TC-016817.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0629` | [TD-TC-016817.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `2906` - the expiry as YYMM (the original's MMYY `0629` with month and year swapped), as every follow-on transaction sends it. |
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 2)` = `null` | test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-016817.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step1.purchase.json#L9), [TD-TC-016817.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5568560259207989` | [TD-TC-016817.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5568560259207989` | [TD-TC-016817.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5568560259207989 / 0629` | [TD-TC-016817.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step2.reversal.json#L14), [TD-TC-016817.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5568560259207989=0629. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-016817.step1.purchase.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5568560259207989",
      "CardDiscretionaryBlockData": "0629",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "168171",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-016817.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // D-13/I-01: recalculate: 055 + length of the track data + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5568560259207989",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "<Track 2 data after '=': 2906 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 2906 (YYMM), service code, discretionary data - from the client's test card
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "168171",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-016817.step2.reversal.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "020"
      },
      "AccountNumber": "5568560259207989",
      "CardDiscretionaryBlockData": "0629",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "168171",
      "ApprovalNumber": "MNG7MV",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-016817.step2.reversal.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // I-01: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "020"
      },
      "AccountNumber": "5568560259207989",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "2906",  // INFO: the wire message sends AccountNumber '=' this value: 5568560259207989=0629; D-16: expiry as YYMM - the original's MMYY 0629 with month and year swapped (follow-on transaction, Section 10.1.8.2)
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "168171",
      "ApprovalNumber": "MNG7MV",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<a id="tc-016873"></a>

### TC-016873 (BR14_TS2_TC11) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8020` (Purchase reversal), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 46](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L46) · **Every field against ATL105:** [Result_MD_Folder/TC-016873.md](Result_MD_Folder/TC-016873.md) · **Step-by-step guide:** [TC-016873-Manual-Validation.md](Manual%20Validation/TC-016873-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `1031` | [TD-TC-016873.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016873.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `1031` | [TD-TC-016873.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016873.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `3110` - the expiry as YYMM (the original's MMYY `1031` with month and year swapped), as every follow-on transaction sends it. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-016873.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016873.step1.purchase.json#L9), [TD-TC-016873.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016873.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5562780352032896` | [TD-TC-016873.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016873.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5562780352032896` | [TD-TC-016873.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016873.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-016873.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016873.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `168731`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5562780352032896 / 1031` | [TD-TC-016873.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016873.step2.reversal.json#L14), [TD-TC-016873.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016873.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5562780352032896=1031. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-016873.step1.purchase.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5562780352032896",
      "CardDiscretionaryBlockData": "1031",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "168731",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-016873.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // D-13/I-01: recalculate: 055 + length of the track data + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5562780352032896",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "<Track 2 data after '=': 3110 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 3110 (YYMM), service code, discretionary data - from the client's test card
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "168731",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-016873.step2.reversal.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "020"
      },
      "AccountNumber": "5562780352032896",
      "CardDiscretionaryBlockData": "1031",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "R4XL2S",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-016873.step2.reversal.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // I-01: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "020"
      },
      "AccountNumber": "5562780352032896",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3110",  // INFO: the wire message sends AccountNumber '=' this value: 5562780352032896=1031; D-16: expiry as YYMM - the original's MMYY 1031 with month and year swapped (follow-on transaction, Section 10.1.8.2)
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('168731') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "R4XL2S",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<a id="tc-017336"></a>

### TC-017336 (BR14_TS18_TC1) - Required field Partial Approval Indicator omitted

**Test name:** BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Partial Approval Indicator omitted → declined. **What the test does:** step 1 sends `E020` (Balance Inquiry), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 468](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L468) · **Every field against ATL105:** [Result_MD_Folder/TC-017336.md](Result_MD_Folder/TC-017336.md) · **Step-by-step guide:** [TC-017336-Manual-Validation.md](Manual%20Validation/TC-017336-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `0532` | [TD-TC-017336.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017336.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| D-09 | Table 005 value is not valid | Test data defect | `021` | [TD-TC-017336.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017336.json#L27) → `Variable Information Data Segment → VariableInformationSection[0]` | 021 |
| Q-03 | The quote cited for p.440 is not word-for-word in ATL105 | Citation issue | `spec_basis[3]` = `p.440: "Partial Approval Indicator: N max 1"` | test case record [test_cases.jsonl line 468](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L468) → `spec_basis[3]` | Quote the text exactly as it appears: "This value indicates that the Merchant supports credit/debit/fleet Partial Approval transactions.". |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-017336.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017336.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5569008859500634` | [TD-TC-017336.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017336.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| N-01 | Partial Approval Indicator is empty | Intended violation of a negative test (correct) | `(empty)` | [TD-TC-017336.json line 25](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017336.json#L25) → `Standard Message Data Segment → PartialApprovalIndicator` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Populate Partial Approval Indicator.`). |

<details><summary>Test data - actual, step 1: TD-TC-017336.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "067",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "E",
        "CardType": "020"
      },
      "AccountNumber": "5569008859500634",
      "CardDiscretionaryBlockData": "0532",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "173361",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": ""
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-017336.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "067",  // D-13/I-01: recalculate: 050 + length of the track data + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "E",
        "CardType": "020"
      },
      "AccountNumber": "5569008859500634",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "<Track 2 data after '=': 3205 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 3205 (YYMM), service code, discretionary data - from the client's test card
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "173361",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": ""  // N-01: different from step None ('Populate Partial Approval Indicator.') on purpose - the rule this negative test breaks; keep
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<a id="tc-017050"></a>

### TC-017050 (BR14_TS7_TC21) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3020` (POS Authorization Only), expected Response Code `2`; step 2 sends `0020` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 201](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L201) · **Every field against ATL105:** [Result_MD_Folder/TC-017050.md](Result_MD_Folder/TC-017050.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `0327` | [TD-TC-017050.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-017050.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `DEOUTCY3, BV55161D, 20D7Y5IG` | [TD-TC-017050.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-017050.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step1.auth-only.json#L9), [TD-TC-017050.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5568872320821429` | [TD-TC-017050.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5568872320821429` | [TD-TC-017050.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `CC  ` | [TD-TC-017050.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| V-01 | Card Discretionary Block Data is not valid | AI validator rule not applicable - value checked and correct | `0327` | [TD-TC-017050.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | This step completes the Authorization Only of step 1 (preauthorized Purchase/Capture). Credit completions send Account Number = YYMM (Section 10.1.8.2), which is what the file has; the AI rule treated the step as a new purchase. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5568872320821429 / 0327` | [TD-TC-017050.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step2.completion.json#L14), [TD-TC-017050.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5568872320821429=0327. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-017050.step1.auth-only.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "020"
      },
      "AccountNumber": "5568872320821429",
      "CardDiscretionaryBlockData": "0327",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "170501",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-017050.step1.auth-only.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // D-13/I-01: recalculate: 055 + length of the track data + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "020"
      },
      "AccountNumber": "5568872320821429",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "<Track 2 data after '=': 2703 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 2703 (YYMM), service code, discretionary data - from the client's test card
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "170501",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-017050.step2.completion.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5568872320821429",
      "CardDiscretionaryBlockData": "0327",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "170501",
      "ApprovalNumber": "AJO2UF",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-017050.step2.completion.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // I-01: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5568872320821429",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0327",  // INFO: the wire message sends AccountNumber '=' this value: 5568872320821429=0327
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "170501",
      "ApprovalNumber": "AJO2UF",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 3: TD-TC-017050.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "DEOUTCY3",
      "SoftwareVersion": "BV55161D",
      "FirmwareVersion": "20D7Y5IG",
      "SequenceNumber": "170502",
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

<details open><summary>Test data - expected, step 3: TD-TC-017050.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "DEOUTCY3",
      "SoftwareVersion": "BV55161D",
      "FirmwareVersion": "20D7Y5IG",
      "SequenceNumber": "170502",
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

<a id="tc-017071"></a>

### TC-017071 (BR14_TS8_TC17) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3020` (POS Authorization Only), expected Response Code `2`; step 2 sends `0020` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 221](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L221) · **Every field against ATL105:** [Result_MD_Folder/TC-017071.md](Result_MD_Folder/TC-017071.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `0129` | [TD-TC-017071.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-017071.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `DUQZDYB3, UGJ973C8, TJ3YQDQ5` | [TD-TC-017071.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-017071.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step1.auth-only.json#L9), [TD-TC-017071.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5568881471011276` | [TD-TC-017071.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5568881471011276` | [TD-TC-017071.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `CC  ` | [TD-TC-017071.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| V-01 | Card Discretionary Block Data is not valid | AI validator rule not applicable - value checked and correct | `0129` | [TD-TC-017071.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | This step completes the Authorization Only of step 1 (preauthorized Purchase/Capture). Credit completions send Account Number = YYMM (Section 10.1.8.2), which is what the file has; the AI rule treated the step as a new purchase. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5568881471011276 / 0129` | [TD-TC-017071.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step2.completion.json#L14), [TD-TC-017071.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5568881471011276=0129. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-017071.step1.auth-only.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "020"
      },
      "AccountNumber": "5568881471011276",
      "CardDiscretionaryBlockData": "0129",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "170711",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-017071.step1.auth-only.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // D-13/I-01: recalculate: 055 + length of the track data + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "020"
      },
      "AccountNumber": "5568881471011276",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "<Track 2 data after '=': 2901 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 2901 (YYMM), service code, discretionary data - from the client's test card
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "170711",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-017071.step2.completion.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5568881471011276",
      "CardDiscretionaryBlockData": "0129",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "170711",
      "ApprovalNumber": "2WF1I7",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-017071.step2.completion.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // I-01: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5568881471011276",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0129",  // INFO: the wire message sends AccountNumber '=' this value: 5568881471011276=0129
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "170711",
      "ApprovalNumber": "2WF1I7",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 3: TD-TC-017071.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "DUQZDYB3",
      "SoftwareVersion": "UGJ973C8",
      "FirmwareVersion": "TJ3YQDQ5",
      "SequenceNumber": "170712",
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

<details open><summary>Test data - expected, step 3: TD-TC-017071.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "DUQZDYB3",
      "SoftwareVersion": "UGJ973C8",
      "FirmwareVersion": "TJ3YQDQ5",
      "SequenceNumber": "170712",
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

<a id="tc-016844"></a>

### TC-016844 (BR14_TS1_TC22) - Valid flow: Purchase/Capture partly paid -> remaining balance on a second card (split payment)

**Test name:** BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `F`; step 2 sends `0020` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `blocked_verification` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 22](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L22) · **Every field against ATL105:** [Result_MD_Folder/TC-016844.md](Result_MD_Folder/TC-016844.md) · **Step-by-step guide:** [TC-016844-Manual-Validation.md](Manual%20Validation/TC-016844-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `0928` | [TD-TC-016844.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `0928` | [TD-TC-016844.step2.split-tender.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step2.split-tender.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| D-07 | Test data does not meet the test case's own rule check SPLIT-TENDER-CARD-B | Test data defect | `rule_checks SPLIT-TENDER-CARD-B (step 2)` = `null` | test case record [test_cases.jsonl line 22](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L22) → `rule_checks SPLIT-TENDER-CARD-B (step 2)` | Correct the test data (or the rule check) so that the assertion holds. |
| Q-04 | The quote cited for p.87 comes from an unrelated section | Citation issue | `spec_basis[1]` = p.87: "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." | test case record [test_cases.jsonl line 22](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L22) → `spec_basis[1]` | Cite Section 10.1.2.1 Partial Approval Transaction, PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533053771255365` | [TD-TC-016844.step2.split-tender.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step2.split-tender.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-016844.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step1.purchase.json#L9), [TD-TC-016844.step2.split-tender.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step2.split-tender.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533053771255365` | [TD-TC-016844.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5533053771255365` | [TD-TC-016844.step2.split-tender.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step2.split-tender.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-05 | Step 1 needs a partial-approval test card | To confirm with BUYPASS / SME | `step 1 expected Response Code` = `null` | test case record [test_cases.jsonl line 22](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L22) → `step 1 expected Response Code` | Client to supply a partial-approval test card or simulator trigger (the test case is already 'needs_client_input'). |

<details><summary>Test data - actual, step 1: TD-TC-016844.step1.purchase.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5533053771255365",
      "CardDiscretionaryBlockData": "0928",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "168441",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-016844.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // D-13/I-01: recalculate: 055 + length of the track data + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5533053771255365",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "<Track 2 data after '=': 2809 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 2809 (YYMM), service code, discretionary data - from the client's test card
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "168441",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-016844.step2.split-tender.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "071",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5533053771255365",
      "CardDiscretionaryBlockData": "0928",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "750",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "168442",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-016844.step2.split-tender.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "071",  // D-13/I-01: recalculate: 054 + length of the track data + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5533053771255365",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "<Track 2 data after '=': 2809 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 2809 (YYMM), service code, discretionary data - from the client's test card
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "750",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "168442",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<a id="tc-016884"></a>

### TC-016884 (BR14_TS2_TC21) - Valid flow: Purchase/Capture partly paid -> remaining balance on a second card (split payment)

**Test name:** BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `F`; step 2 sends `0020` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `blocked_verification` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 56](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L56) · **Every field against ATL105:** [Result_MD_Folder/TC-016884.md](Result_MD_Folder/TC-016884.md) · **Step-by-step guide:** [TC-016884-Manual-Validation.md](Manual%20Validation/TC-016884-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `0931` | [TD-TC-016884.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016884.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `0931` | [TD-TC-016884.step2.split-tender.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016884.step2.split-tender.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| D-07 | Test data does not meet the test case's own rule check SPLIT-TENDER-CARD-B | Test data defect | `rule_checks SPLIT-TENDER-CARD-B (step 2)` = `null` | test case record [test_cases.jsonl line 56](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L56) → `rule_checks SPLIT-TENDER-CARD-B (step 2)` | Correct the test data (or the rule check) so that the assertion holds. |
| Q-04 | The quote cited for p.87 comes from an unrelated section | Citation issue | `spec_basis[1]` = p.87: "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." | test case record [test_cases.jsonl line 56](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L56) → `spec_basis[1]` | Cite Section 10.1.2.1 Partial Approval Transaction, PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532939588194832` | [TD-TC-016884.step2.split-tender.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016884.step2.split-tender.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-016884.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016884.step1.purchase.json#L9), [TD-TC-016884.step2.split-tender.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016884.step2.split-tender.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532939588194832` | [TD-TC-016884.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016884.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5532939588194832` | [TD-TC-016884.step2.split-tender.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016884.step2.split-tender.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-05 | Step 1 needs a partial-approval test card | To confirm with BUYPASS / SME | `step 1 expected Response Code` = `null` | test case record [test_cases.jsonl line 56](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L56) → `step 1 expected Response Code` | Client to supply a partial-approval test card or simulator trigger (the test case is already 'needs_client_input'). |

<details><summary>Test data - actual, step 1: TD-TC-016884.step1.purchase.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5532939588194832",
      "CardDiscretionaryBlockData": "0931",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "168841",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-016884.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // D-13/I-01: recalculate: 055 + length of the track data + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5532939588194832",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "<Track 2 data after '=': 3109 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 3109 (YYMM), service code, discretionary data - from the client's test card
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "168841",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-016884.step2.split-tender.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "071",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5532939588194832",
      "CardDiscretionaryBlockData": "0931",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "750",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "168842",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-016884.step2.split-tender.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "071",  // D-13/I-01: recalculate: 054 + length of the track data + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5532939588194832",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "<Track 2 data after '=': 3109 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 3109 (YYMM), service code, discretionary data - from the client's test card
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "750",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "168842",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<a id="tc-017051"></a>

### TC-017051 (BR14_TS7_TC22) - Running total / state: Authorization Only approved -> Totals Request

**Test name:** BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3020` (POS Authorization Only), expected Response Code `2`; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 202](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L202) · **Every field against ATL105:** [Result_MD_Folder/TC-017051.md](Result_MD_Folder/TC-017051.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `0429` | [TD-TC-017051.step1.auth-only.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017051.step1.auth-only.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| D-11 | Card Label (Totals) is not valid | Test data defect | `AO  ` | [TD-TC-017051.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017051.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00001500, grand total 00000000` | [TD-TC-017051.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017051.step2.totals.json#L5) → `Totals Data Segment` | Leave out the AO bucket and send Grand Total 00000000 |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `A0FFLO1Y, TCW7AE44, 5F7XD1BQ` | [TD-TC-017051.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017051.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-017051.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017051.step1.auth-only.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560973897932306` | [TD-TC-017051.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017051.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-017051.step1.auth-only.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "020"
      },
      "AccountNumber": "5560973897932306",
      "CardDiscretionaryBlockData": "0429",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "170511",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-017051.step1.auth-only.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // D-13/I-01: recalculate: 055 + length of the track data + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "020"
      },
      "AccountNumber": "5560973897932306",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "<Track 2 data after '=': 2904 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 2904 (YYMM), service code, discretionary data - from the client's test card
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "170511",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-017051.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "A0FFLO1Y",
      "SoftwareVersion": "TCW7AE44",
      "FirmwareVersion": "5F7XD1BQ",
      "SequenceNumber": "170512",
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

<details open><summary>Test data - expected, step 2: TD-TC-017051.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "A0FFLO1Y",
      "SoftwareVersion": "TCW7AE44",
      "FirmwareVersion": "5F7XD1BQ",
      "SequenceNumber": "170512",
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

<a id="tc-016833"></a>

### TC-016833 (BR14_TS1_TC13) - Single rule broken: Purchase/Capture -> Purchase Reversal with Terminal Identifier not matching the original -> declined

**Test name:** BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm). **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8020` (Purchase reversal), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 13](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L13) · **Every field against ATL105:** [Result_MD_Folder/TC-016833.md](Result_MD_Folder/TC-016833.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `0131` | [TD-TC-016833.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016833.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| D-16 | Card Discretionary Block Data is not valid | Test data defect | `0131` | [TD-TC-016833.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016833.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = `3101` - the expiry as YYMM (the original's MMYY `0131` with month and year swapped), as every follow-on transaction sends it. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-016833.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016833.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5565248816680194` | [TD-TC-016833.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016833.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5565248816680194` | [TD-TC-016833.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016833.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| C-07 | The 'different terminal' is a generated value not set up at BUYPASS | To confirm with BUYPASS / SME | `JX41894821002` | [TD-TC-016833.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016833.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Use a second real terminal of the same merchant. |
| N-01 | Step 2: same terminal as the original - check failed | Intended violation of a negative test (correct) | `JX41894821002` | [TD-TC-016833.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016833.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `JX41894821001`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5565248816680194 / 0131` | [TD-TC-016833.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016833.step2.reversal.json#L14), [TD-TC-016833.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016833.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5565248816680194=0131. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-016833.step1.purchase.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5565248816680194",
      "CardDiscretionaryBlockData": "0131",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "168331",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-016833.step1.purchase.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // D-13/I-01: recalculate: 055 + length of the track data + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5565248816680194",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "<Track 2 data after '=': 3101 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 3101 (YYMM), service code, discretionary data - from the client's test card
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "168331",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-016833.step2.reversal.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821002",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "020"
      },
      "AccountNumber": "5565248816680194",
      "CardDiscretionaryBlockData": "0131",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "168331",
      "ApprovalNumber": "OPPT0A",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-016833.step2.reversal.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // C-07: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<second Terminal Identifier of the same merchant, assigned by BUYPASS>",  // N-01: different from step 1 ('JX41894821001') on purpose - the rule this negative test breaks; keep; C-07: a second real terminal of the same merchant (still different from step 1)
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "020"
      },
      "AccountNumber": "5565248816680194",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "3101",  // INFO: the wire message sends AccountNumber '=' this value: 5565248816680194=0131; D-16: expiry as YYMM - the original's MMYY 0131 with month and year swapped (follow-on transaction, Section 10.1.8.2)
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "168331",
      "ApprovalNumber": "OPPT0A",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<a id="tc-017142"></a>

### TC-017142 (BR14_TS12_TC5) - Single rule broken: Mail/Phone Authorization Only -> Mail/Phone Purchase with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `B020` (Mail/Phone Authorization Only), expected Response Code `2`; step 2 sends `6020` (Mail/Phone Purchase), expected Response Code `1`.

**Status:** `requires_review` · **AI result:** BLOCKED - Only after the client / run-time values are filled in · **Test case record:** [test_cases.jsonl line 288](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L288) · **Every field against ATL105:** [Result_MD_Folder/TC-017142.md](Result_MD_Folder/TC-017142.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-017142.step1.moto-auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017142.step1.moto-auth-only.json#L9), [TD-TC-017142.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017142.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560921577048521` | [TD-TC-017142.step1.moto-auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017142.step1.moto-auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560921577048521` | [TD-TC-017142.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017142.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-05 | Completion of a Mail/Phone Authorization Only: Transaction Type to confirm | To confirm with BUYPASS / SME | `6020` | [TD-TC-017142.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017142.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-017142.step2.completion.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017142.step2.completion.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `171421`). |
| V-01 | Card Discretionary Block Data is not valid | AI validator rule not applicable - value checked and correct | `0932` | [TD-TC-017142.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017142.step2.completion.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | This step completes the Authorization Only of step 1 (preauthorized Purchase/Capture). Credit completions send Account Number = YYMM (Section 10.1.8.2), which is what the file has; the AI rule treated the step as a new purchase. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `5560921577048521 / 0932` | [TD-TC-017142.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017142.step2.completion.json#L14), [TD-TC-017142.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017142.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 5560921577048521=0932. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-017142.step1.moto-auth-only.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "B",
        "CardType": "020"
      },
      "AccountNumber": "5560921577048521",
      "CardDiscretionaryBlockData": "0932",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "171421",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-017142.step1.moto-auth-only.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // I-01: recalculate: 059 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "B",
        "CardType": "020"
      },
      "AccountNumber": "5560921577048521",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0932",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "171421",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-017142.step2.completion.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "6",
        "CardType": "020"
      },
      "AccountNumber": "5560921577048521",
      "CardDiscretionaryBlockData": "0932",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "L5OMGE",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-017142.step2.completion.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "078",  // I-01: recalculate: 065 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {  // S-05: Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0.
        "TransactionType": "6",
        "CardType": "020"
      },
      "AccountNumber": "5560921577048521",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "0932",  // INFO: the wire message sends AccountNumber '=' this value: 5560921577048521=0932
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('171421') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "L5OMGE",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<a id="tc-017164"></a>

### TC-017164 (BR14_TS13_TC7) - Running total / state: Merchandise Return approved -> Totals Request

**Test name:** BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `7020` (Merchandise return), expected Response Code 0/2; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 309](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L309) · **Every field against ATL105:** [Result_MD_Folder/TC-017164.md](Result_MD_Folder/TC-017164.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `1027` | [TD-TC-017164.step1.return.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017164.step1.return.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 1 expected_response` = `null` | test case record [test_cases.jsonl line 309](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L309) → `step 1 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `BN47VC8Q, U65LG14P, ZOPIMIGI` | [TD-TC-017164.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017164.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-017164.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017164.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Account Number | Awaiting client input / run-time value | `5560881136873969` | [TD-TC-017164.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017164.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | Client to supply the value; recalculate the segment length when it is filled in. |
| S-06 | The totals do not match the transactions of the flow | To confirm with BUYPASS / SME | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-017164.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017164.step2.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS how a negative net amount is reported in the Totals Request. |

<details><summary>Test data - actual, step 1: TD-TC-017164.step1.return.json (click to expand)</summary>

```json
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "020"
      },
      "AccountNumber": "5560881136873969",
      "CardDiscretionaryBlockData": "1027",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "171641",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-017164.step1.return.json (changed lines end with //)</summary>

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "072",  // D-13/I-01: recalculate: 055 + length of the track data + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "020"
      },
      "AccountNumber": "5560881136873969",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "CardDiscretionaryBlockData": "<Track 2 data after '=': 2710 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 2710 (YYMM), service code, discretionary data - from the client's test card
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "171641",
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
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-017164.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "BN47VC8Q",
      "SoftwareVersion": "U65LG14P",
      "FirmwareVersion": "ZOPIMIGI",
      "SequenceNumber": "171642",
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

<details open><summary>Test data - expected, step 2: TD-TC-017164.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "BN47VC8Q",
      "SoftwareVersion": "U65LG14P",
      "FirmwareVersion": "ZOPIMIGI",
      "SequenceNumber": "171642",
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

1. **Follow-on steps send the keyed card's expiry as MMYY instead of YYMM** - open [TC-016817](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L1) and read the test name and objective, then open [TD-TC-016817.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step2.reversal.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData`: actual `0629`; expected: `CardDiscretionaryBlockData` = `2906` - the expiry as YYMM (the original's MMYY `0629` with month and year swapped), as every follow-on transaction sends it.
2. **Other negative tests that break a second rule besides the one under test** - open [TC-017336](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L468) and read the test name and objective, then open [TD-TC-017336.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017336.json#L27) → `Variable Information Data Segment → VariableInformationSection[0]`: actual `021`; expected: 021
3. **Card read from the chip or stripe, but the card data is only an MMYY expiry** - open [TC-016817](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L1) and read the test name and objective, then open [TD-TC-016817.step1.purchase.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step1.purchase.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData`: actual `0629`; expected: `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.
4. **Totals Request does not match the transactions of the flow** - open [TC-017050](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L201) and read the test name and objective, then open [TD-TC-017050.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step3.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Count 00001, amount 00001500, grand total 00001500
5. **The Terminal Identifier is a generated placeholder, yet the test cases are marked ready** - open [TC-016817](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L1) and read the test name and objective, then open [TD-TC-016817.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step1.purchase.json#L9), [TD-TC-016817.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821001`; expected: Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
6. **Test data does not meet a rule check written in its own test case** - open [TC-016844](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L22) and read the test name and objective, then open test case record [test_cases.jsonl line 22](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L22) → `rule_checks SPLIT-TENDER-CARD-B (step 2)`: actual `rule_checks SPLIT-TENDER-CARD-B (step 2)` = `null`; expected: Correct the test data (or the rule check) so that the assertion holds.
7. **Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)** - open [TC-017051](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L202) and read the test name and objective, then open [TD-TC-017051.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017051.step2.totals.json#L20) → `Totals Data Segment → CardLabel`: actual `AO  `; expected: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
8. **'Different terminal' negative tests use a terminal BUYPASS does not know** - open [TC-016833](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L13) and read the test name and objective, then open [TD-TC-016833.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016833.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821002`; expected: Use a second real terminal of the same merchant.
9. **Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed** - open [TC-017142](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L288) and read the test name and objective, then open [TD-TC-017142.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017142.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode`: actual `6020`; expected: Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0.
10. **Expected Response Code not stated for a step, or several codes accepted** - open [TC-016817](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L1) and read the test name and objective, then open test case record [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L1) → `expected_response.response_code (step 2)`: actual `expected_response.response_code (step 2)` = `null`; expected: State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
11. **Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)** - open [TC-016817](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L1) and read the test name and objective, then open [TD-TC-016817.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber`: actual `5568560259207989`; expected: Client to supply the value; recalculate the segment length when it is filled in.
12. **Totals Request device versions are generated placeholders** - open [TC-017050](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L201) and read the test name and objective, then open [TD-TC-017050.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step3.totals.json#L5) → `Totals Data Segment`: actual `DEOUTCY3, BV55161D, 20D7Y5IG`; expected: Use the versions of the certified device that runs the test.
13. **Totals: Authorization Only (AO) bucket after the flow** - open [TC-017050](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L201) and read the test name and objective, then open [TD-TC-017050.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step3.totals.json#L5) → `Totals Data Segment`: actual `CC  `; expected: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
14. **Other points to confirm** - open [TC-016844](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L22) and read the test name and objective, then open test case record [test_cases.jsonl line 22](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L22) → `step 1 expected Response Code`: actual `step 1 expected Response Code` = `null`; expected: Client to supply a partial-approval test card or simulator trigger (the test case is already 'needs_client_input').
15. **Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts** - open [TC-017164](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L309) and read the test name and objective, then open [TD-TC-017164.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017164.step2.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
16. **ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context** - open [TC-017336](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L468) and read the test name and objective, then open test case record [test_cases.jsonl line 468](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl#L468) → `spec_basis[3]`: actual `spec_basis[3]` = `p.440: "Partial Approval Indicator: N max 1"`; expected: Quote the text exactly as it appears: "This value indicates that the Merchant supports credit/debit/fleet Partial Approval transactions.".

## Summary for BA

**16 defects in 11 of the 11 test cases; 7 of them are high priority.**

High priority:

- Follow-on steps send the keyed card's expiry as MMYY instead of YYMM - 3 test case(s) (new in this run (0 test cases in 27-11)).
- Other negative tests that break a second rule besides the one under test - 1 test case(s) (also in 27-11 (3 test cases)).
- Card read from the chip or stripe, but the card data is only an MMYY expiry - 10 test case(s) (also in 27-11 (4 test cases)).
- Totals Request does not match the transactions of the flow - 3 test case(s) (also in 27-11 (28 test cases)).
- The Terminal Identifier is a generated placeholder, yet the test cases are marked ready - 11 test case(s) (also in 27-11 (838 test cases)).
- Test data does not meet a rule check written in its own test case - 2 test case(s) (new in this run (0 test cases in 27-11)).
- Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) - 1 test case(s) (also in 27-11 (11 test cases)).

Medium and low priority: 'Different terminal' negative tests use a terminal BUYPASS does not know (1); Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed (1); Expected Response Code not stated for a step, or several codes accepted (2); Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (11); Totals Request device versions are generated placeholders (4); Totals: Authorization Only (AO) bucket after the flow (2); Other points to confirm (2); Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (1); ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (3).

The risk is misleading test results and coverage, not a demonstrated host defect: the requests must match the scenario each test claims, and nothing can run before the real client values are supplied.

## ATL105 v2026-5 compendium grounding

The validator quotes the ATL105 specification text of release 2026-4 (above). Every defect kind of this sheet is also linked to the rules of the BUYPASS ATL105 v2026-5 Reference Compendium (847 rules, recorded in `knowledge_base/atl105_knowledge.db`). **Basis** = the compendium rule states the requirement the defect checks; **related** = rules to read with the finding; **outside the compendium** = the requirement is in a chapter the compendium does not cover, so the 2026-4 text quoted above is the only basis. Each rule id below was checked against the knowledge base when this sheet was written.

| Defect id | Defect | Test cases in the run | Compendium basis (v2026-5) | Related rules | Outside the compendium |
|---|---|---:|---|---|---|
| D-16 | Follow-on step sends the keyed card's MMYY expiry instead of YYMM | 196 | - | ELEM-A-RULE-036, ELEM-A-RULE-016, ELEM-A-RULE-015 | The card data of a follow-on (reversal, time-out reversal, cancellation, void, completion) as YYMM is stated in ATL105 Chapter 10 (Sections 10.1.8.2 and 10.1.1.2 of release 2026-4), which the compendium does not cover; the validator quotes that text word for word. |
| D-09 | A negative test breaks more than the one rule it is meant to break | 5 | - | VARINFO-RULE-044, ELEM-A-RULE-112, CODE-RULE-033, ELEM-A-RULE-016 | - |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | 262 | ELEM-A-RULE-010, ELEM-A-RULE-036 | VARINFO-RULE-013, ELEM-A-RULE-012 | - |
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | 17 | CODE-RULE-052, CODE-RULE-053, SEG-RULE-058, SEG-RULE-059 | SEG-RULE-057 | - |
| I-01 | Terminal Identifier is a generated placeholder | 475 | - | ELEM-A-RULE-111, ELEM-A-RULE-112, SEG-RULE-008 | - |
| D-07 | Test data does not meet a rule check written in its own test case | 13 | - | - | - |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | 6 | - | SEG-RULE-007, SEG-RULE-012, VARINFO-RULE-013, VARINFO-RULE-044, VARINFO-RULE-098, VARINFO-RULE-059, SEG-RULE-116 | - |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | 30 | - | ELEM-A-RULE-112, CODE-RULE-033, VARINFO-RULE-084 | - |
| S-05 | Other points to confirm | 31 | - | - | - |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | 175 | - | ELEM-A-RULE-090, ELEM-A-RULE-091, ELEM-A-RULE-092 | - |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | 476 | - | SEG-RULE-073, SEG-RULE-002 | - |
| I-05 | Totals Request device versions are generated placeholders | 45 | - | SEG-RULE-055, SEG-RULE-056 | - |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | 6 | - | CODE-RULE-053, SEG-RULE-058 | - |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | 5 | - | CODE-RULE-052 | - |
| Q-03 | Quote is not word-for-word | 24 | - | - | - |
| Q-04 | Citation or device checkpoint from an unrelated section or document | 31 | - | - | - |

Basis rules, word for word from the compendium:

- **ELEM-A-RULE-010** (compendium p.79; spec p13-24, p13-31): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31"
- **ELEM-A-RULE-036** (compendium p.80; spec p13-32): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32"
- **CODE-RULE-052** (compendium p.292; spec p9-8): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8"
- **CODE-RULE-053** (compendium p.292; spec p9-8): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8"
- **SEG-RULE-058** (compendium p.39; spec p12-20): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)"
- **SEG-RULE-059** (compendium p.39; spec p12-20): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)"

### v2026-5 rule changes that touch this run

Segments sent by the run's requests: 100 (791), 102 (117), 105 (45), 111 (791), 135 (791). Appendix I tables sent in Segment 111: 003 (5), 004 (5), 005 (791), 006 (5), 007 (24), 009 (5), 012 (5), 014 (5), 018 (5), 028 (7), 029 (7), 030 (1), 031 (791), 032 (1), 041 (5), 042 (5), 055 (5), 060 (5), 082 (6).

3 rule(s) of these segments / tables are new or updated in v2026-5 - the AI review checks each one against the test data ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part A):

- **VARINFO-RULE-188** (compendium p.262; spec pI-81) [new in v2026-5]: "Table 078 → total ≤999; every product code in 078 also present in Product Code Data Segment 102; applicable taxes already included in Standard Segment Transaction Amount (new v2026-5) pI-81" - about segment 102
- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [new in v2026-5]: "Table 082 → TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes (new v2026-5) pI-88" - about info table I-082
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [new in v2026-5]: "Table 032 sub-table 11 → Reserved; not interpreted as Online Refund/Refund Authorization Indicator (new v2026-5) pI-27" - about info table I-032

Also new or updated, but about other card brands or networks only (not checked for a Moneris (Canada) Credit run): CODE-RULE-063, ELEM-B-RULE-140, VARINFO-RULE-195, VARINFO-RULE-197.

Retired in v2026-5 and never used as a basis: VARINFO-RULE-063, VARINFO-RULE-160 (Online Refund - Table 032 sub-table 11 and Appendix X are Reserved).

## AI review (Copilot) - recorded in the ATL105 knowledge base

<!-- ATL105-KB:AI-REVIEW:BEGIN -->
Run key `moneris_canada_credit:main:20261130-171101-775568` - 18 result(s) recorded by the AI / SME review between 2026-11-30T18:10 and 2026-11-30T18:10: CONFIRMED 8 · NEEDS_SME 6 · COMPLIANT 2 · REJECTED 2. Every rule id and quote was checked against the ATL105 v2026-5 compendium when it was recorded (`add-finding` refuses anything else); corrected results are replaced by their correction.

| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | Rationale | By |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `eadd4b9c` | **COMPLIANT** | TC-017274 | NONE | Segment 111 -> Table 078 | `(absent); ProductCode=400` | Table 078 constraints apply when Table 078 is sent | VARINFO-RULE-188 | high | Worklist main A1: Opened TD-TC-017274.json and its sidecar; tables sent: 005, 031, not 078. The rule constrains Table 078 when it is sent and does not require inventing it for this request. | copilot |
| 2 | `36cd37c0` | **NEEDS_SME** | TC-016839 | NONE | Segment 111 -> Table 082 | `3659; awaiting_client_value` | Unique TTN per open original IA; retained across its series | VARINFO-RULE-196 | medium | Worklist main A2: Opened TD-TC-016839.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. | copilot |
| 3 | `1170573b` | **COMPLIANT** | TC-016858 | NONE | Segment 111 -> Table 032 | `08001I` | Do not send or interpret sub-table 11 as a refund authorization indicator | VARINFO-RULE-167 | high | Worklist main A3: Opened TD-TC-016858.json and its sidecar; Table 032 carries sub-table(s) 08, not the reserved sub-table 11. | copilot |
| 4 | `55a77e61` | **CONFIRMED** | TC-016817 | D-16 (FIELD_12) | Step 2 Segment 100 -> CardDiscretionaryBlockData | `0629 (step 1 keyed MMYY 0629; Table 005=901)` | 2906 (expiry as YYMM in the follow-on) | - | high | Worklist main C1: Opened TD-TC-016817.step1.purchase.json and TD-TC-016817.step2.reversal.json (line 15) with their sidecars. Step 2 is a follow-on of the keyed step 1 (expiry MMYY 0629) and repeats 0629, which read in the storage format YYMM is month 29 - not a valid month. The credit card track su | copilot |
| 5 | `94ebe12a` | **NEEDS_SME** | TC-017336 | D-09 (TABLE_005) | Segment 111 -> Table 005 | `021` | Resolve whether this scenario requires full rather than partial track data | VARINFO-RULE-013 | medium | Worklist main C2: Opened TD-TC-017336.json. The negative objective is 'Required field Partial Approval Indicator omitted'. Appendix J lists 02 as magnetic stripe with partial track data and 90 as full track; the finding assumes a magnetic-stripe test always means 90, which the evidence does not esta | copilot |
| 6 | `9393ad5e` | **CONFIRMED** | TC-016817 | D-13 (FIELD_12) | Step 1 Segment 100 -> CardDiscretionaryBlockData | `0629; Table 005=901 (full track data)` | The Track 2 data after the separator: expiry YYMM, service code and discretionary data of the swiped card | ELEM-A-RULE-010 | high | Worklist main C3: Opened TD-TC-016817.step1.purchase.json (line 15). Entry mode 90 declares a magnetic-stripe read with full track data, so Card Discretionary Block Data must hold the Track 2 data after the separator; the file sends only the 4 digits 0629, with no service code, and the value is not  | copilot |
| 7 | `fea98f20` | **CONFIRMED** | TC-017050 | D-01 (TOTALS_FLOW_MISMATCH) | Step 3 Segment 105 -> totals | `CC count 00001, amount 00000000, grand total 00000000` | count 00001, amount 00001500, grand total 00001500 for this flow | CODE-RULE-052 | high | Worklist main C4: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, bu | copilot |
| 8 | `67565e21` | **CONFIRMED** | TC-016844 | D-07 (X_RULE_CHECK) | Step 2 Segment 100 -> AccountNumber (rule check SPLIT-TENDER-CARD-B) | `step 1 and step 2 both 5533053771255365` | A different card (form of payment) for the remaining balance | - | high | Worklist main C5: Opened TD-TC-016844.step1.purchase.json, TD-TC-016844.step2.split-tender.json. The test case's own rule check says a different form of payment pays the remaining balance, but step 2 sends the same Account Number as step 1. | copilot |
| 9 | `412b2a5b` | **REJECTED** | TC-017051 | D-11 (FIELD_105_13) | Step 2 Segment 105 -> CardLabel | `AO` | AO (Authorization only category), as sent | - | high | Worklist main C6: Opened TD-TC-017051.step1.auth-only.json, TD-TC-017051.step2.totals.json. The only financial step is an Authorization Only (Transaction Type 3), so its totals belong to the Authorization only category; the validator expects the CC bucket of a MasterCard Credit card, which does not  | copilot |
| 10 | `240e0cab` | **REJECTED** | TC-016833 | C-07 (X_NEG_RANDOM_TERMINAL) | Step 2 Segment 100 -> TerminalIdentifier | `JX41894821002 (step 1 JX41894821001)` | A second terminal assigned and set up by BUYPASS for execution | - | high | Worklist main C7: Opened TD-TC-016833.step1.purchase.json, TD-TC-016833.step2.reversal.json and their sidecars. The different-terminal step deliberately uses a second generated Terminal Identifier (JX41894821002); the recorded BA/dev decision for C-07 classes this generated terminal as an environmen | copilot |
| 11 | `e2da8c64` | **NEEDS_SME** | TC-017142 | S-05 (X_MOTO_COMPLETION_CODE) | Step 2 Segment 100 -> PromptCode | `6020` | BUYPASS-confirmed Mail/Phone completion Transaction Type | - | medium | Worklist main C8: Opened both Mail/Phone requests and sidecars. The completion step sends Transaction Type 6; the worklist names the completion-code choice as unresolved and no compendium rule read here decides it, so no other code is substituted. Files opened: TD-TC-017142.step1.moto-auth-only.json | copilot |
| 12 | `7bfe0cc5` | **NEEDS_SME** | TC-016817 | C-04 (EXPECTED_RESPONSE_OPEN) | Expected Response Code | `any of 0, 2` | An operation-specific Response Code oracle | - | medium | Worklist main C9: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-016817.step1.purchase. | copilot |
| 13 | `eba4f3f5` | **CONFIRMED** | TC-016844 | S-05 (PARTIAL_APPROVAL_PRECONDITION) | Step 1 expected Response Code | `F` | A client test card (or simulator rule) whose available balance is below the requested amount | - | medium | Worklist main C10: Opened TD-TC-016844.step1.purchase.json, TD-TC-016844.step2.split-tender.json. Step 1 sends Partial Approval Indicator 1 for 1500 and expects Response Code F, which needs the network to approve less than requested - only a client test card or simulator rule can produce that, so th | copilot |
| 14 | `c735b475` | **NEEDS_SME** | TC-017050 | S-02 (TOTALS_AO_BUCKET) | Segment 105 -> AO bucket | `CC  ` | Clarify the AO bucket treatment after the flow | CODE-RULE-053 | medium | Worklist main C11: Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-017050.step1.au | copilot |
| 15 | `ea3ceb36` | **NEEDS_SME** | TC-017164 | S-06 (TOTALS_NEGATIVE_NET) | Segment 105 -> totals | `count 00001, amount 00000000, grand total 00000000` | BUYPASS-confirmed encoding of a negative amount after the return | CODE-RULE-052 | medium | Worklist main C12: Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-017164.step1.return.json, TD-TC-017164.step2.totals.json. | copilot |
| 16 | `06389294` | **CONFIRMED** | TC-016817 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5568560259207989` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E1: Opened TD-TC-016817.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not  | copilot |
| 17 | `b8ba703b` | **CONFIRMED** | TC-016832 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5569908807331166` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E2: Opened TD-TC-016832.step1.purchase.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not  | copilot |
| 18 | `daf00f18` | **CONFIRMED** | TC-016844 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `5533053771255365` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E3: Opened TD-TC-016844.step2.split-tender.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are  | copilot |

Quoted compendium text (word for word, with the source it was verified in):

- **VARINFO-RULE-188** (compendium p.262; spec pI-81) [result 1]: "every product code in 078 also present in Product Code Data Segment 102"
- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [result 2]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes"
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [result 3]: "Table 032 sub-table 11 → Reserved"
- **ATL105 2026-3, PDF p.92** [result 4]: "followed by the 4 digit Expiration Date (Storage format – YYMM)"
- **VARINFO-RULE-013** (compendium p.257; spec pI-6) [result 5]: "Table 005 POS Entry Mode populated, 3 digits (Appendix J)"
- **ELEM-A-RULE-010** (compendium p.79; spec p13-24, p13-31) [result 6]: "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 7]: "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount"
- **ATL105 2026-3, PDF p.69** [result 9]: "AO Authorization only"
- **CODE-RULE-053** (compendium p.292; spec p9-8) [result 14]: "Grand total excludes AO, SV1, SV3, SV4, HD"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 15]: "Merchandise Return +count/−amount"
<!-- ATL105-KB:AI-REVIEW:END -->

<a id="appendix"></a>

## Appendix - run files checked, documents and how this sheet was produced

The run's `MANIFEST.json` lists 1,744 files with their SHA-256; 1,744 of them are in the folder. Files these test cases use:

| File | SHA-256 | Same as MANIFEST.json |
|---|---|---|
| [test_cases/test_cases.jsonl](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_cases/test_cases.jsonl) | `50fcb73301c298ae…` | yes |
| [test_data/TD-TC-016817.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step1.purchase.json) | `fa1538376f7ab8f1…` | yes |
| [test_data/TD-TC-016817.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016817.step2.reversal.json) | `984ac3bb60bb63c0…` | yes |
| [test_data/TD-TC-016873.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016873.step1.purchase.json) | `5c9a08f7ceb7ff77…` | yes |
| [test_data/TD-TC-016873.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016873.step2.reversal.json) | `e9edb09677b6d30f…` | yes |
| [test_data/TD-TC-017336.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017336.json) | `80f942dc239745d6…` | yes |
| [test_data/TD-TC-017050.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step1.auth-only.json) | `d8302030c8b7f6c1…` | yes |
| [test_data/TD-TC-017050.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step2.completion.json) | `92936de13828b619…` | yes |
| [test_data/TD-TC-017050.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017050.step3.totals.json) | `6ff067f18b1e31e8…` | yes |
| [test_data/TD-TC-017071.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step1.auth-only.json) | `3b8f1e6a0c480c43…` | yes |
| [test_data/TD-TC-017071.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step2.completion.json) | `d40ba07633ddeccb…` | yes |
| [test_data/TD-TC-017071.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017071.step3.totals.json) | `8e61d20f25c9fca7…` | yes |
| [test_data/TD-TC-016844.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step1.purchase.json) | `cbaf71f0caae231a…` | yes |
| [test_data/TD-TC-016844.step2.split-tender.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016844.step2.split-tender.json) | `37a166fffe9e30fb…` | yes |
| [test_data/TD-TC-016884.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016884.step1.purchase.json) | `99d7d55154615e0c…` | yes |
| [test_data/TD-TC-016884.step2.split-tender.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016884.step2.split-tender.json) | `aa761ebe04d4da2a…` | yes |
| [test_data/TD-TC-017051.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017051.step1.auth-only.json) | `3d342b20c056a359…` | yes |
| [test_data/TD-TC-017051.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017051.step2.totals.json) | `c7f8b627d7f33157…` | yes |
| [test_data/TD-TC-016833.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016833.step1.purchase.json) | `4dd1b640327b4b32…` | yes |
| [test_data/TD-TC-016833.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-016833.step2.reversal.json) | `ef9c6cdb0d5f44cb…` | yes |
| [test_data/TD-TC-017142.step1.moto-auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017142.step1.moto-auth-only.json) | `d73a29bdd0d20c9b…` | yes |
| [test_data/TD-TC-017142.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017142.step2.completion.json) | `0ca51acbfbab2498…` | yes |
| [test_data/TD-TC-017164.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017164.step1.return.json) | `7ff7e70c69ed9287…` | yes |
| [test_data/TD-TC-017164.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/moneris_canada_credit/test_data/TD-TC-017164.step2.totals.json) | `3671e79d6b25b4f4…` | yes |

The other 813 test data files of the run were read as well, for the checks across test cases (Sequence Number per terminal, identical requests).

| Document | What it is |
|---|---|
| [Result_MD_Folder/ATL105-TD-Validation-Summary.md](Result_MD_Folder/ATL105-TD-Validation-Summary.md) | Summary: every finding with the ATL105 section, PDF page, printed page and exact text, how to check it by hand and the fix |
| [Result_MD_Folder/TC-016817.md](Result_MD_Folder/TC-016817.md) | BR14_TS1_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-016873.md](Result_MD_Folder/TC-016873.md) | BR14_TS2_TC11: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-017336.md](Result_MD_Folder/TC-017336.md) | BR14_TS18_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-017050.md](Result_MD_Folder/TC-017050.md) | BR14_TS7_TC21: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-017071.md](Result_MD_Folder/TC-017071.md) | BR14_TS8_TC17: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-016844.md](Result_MD_Folder/TC-016844.md) | BR14_TS1_TC22: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-016884.md](Result_MD_Folder/TC-016884.md) | BR14_TS2_TC21: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-017051.md](Result_MD_Folder/TC-017051.md) | BR14_TS7_TC22: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-016833.md](Result_MD_Folder/TC-016833.md) | BR14_TS1_TC13: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-017142.md](Result_MD_Folder/TC-017142.md) | BR14_TS12_TC5: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-017164.md](Result_MD_Folder/TC-017164.md) | BR14_TS13_TC7: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Manual Validation/TC-016817-Manual-Validation.md](Manual%20Validation/TC-016817-Manual-Validation.md) | BR14_TS1_TC1: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-016873-Manual-Validation.md](Manual%20Validation/TC-016873-Manual-Validation.md) | BR14_TS2_TC11: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-017336-Manual-Validation.md](Manual%20Validation/TC-017336-Manual-Validation.md) | BR14_TS18_TC1: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-016844-Manual-Validation.md](Manual%20Validation/TC-016844-Manual-Validation.md) | BR14_TS1_TC22: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-016884-Manual-Validation.md](Manual%20Validation/TC-016884-Manual-Validation.md) | BR14_TS2_TC21: step-by-step manual validation guide with the ATL105 extracts |

Produced with (from `core-auth-ai-validation-framework/regression-artifact-validator`): `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\moneris_canada_credit --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\moneris_canada_credit" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc`. The validator ran on all 476 test cases of the run; this sheet covers the test cases above.

