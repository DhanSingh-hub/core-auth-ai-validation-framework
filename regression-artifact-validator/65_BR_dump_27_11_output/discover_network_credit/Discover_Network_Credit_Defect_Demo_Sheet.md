# Discover Network Credit run 65BR-27-11: defect demo sheet for the BA review

> <!-- ATL105-KB:EASY-READ --> **Easier to read:** [Discover_Network_Credit_Defect_Sheet_Easy_Read.md](Discover_Network_Credit_Defect_Sheet_Easy_Read.md) lists only the defects, each with one example test case - test data, where the issue is, actual and expected value, what is wrong, and the ATL105 2026-3 PDF page to check it by hand. This sheet keeps the full technical detail.

## Purpose and scope

This sheet validates the AI-generated run `discover_network_credit` (main run, 820 test cases) with the ATL105 validator and the ATL105 v2026-5 knowledge base. It shows what changed since the previous recorded run, every defect the validator finds with all affected test cases, and the actual and expected test data of representative test cases. Every finding was produced by the ATL105 validator from the test case definitions and their test data files, every ATL105 text quoted here was found word for word on its PDF page, and every compendium rule cited was checked against the knowledge base.

| Item | Value |
|---|---|
| Run | [discover_network_credit](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/) - MasterCard Credit run of 27 Nov 2026, build `atl105-full-generated-7dacbd0a37` (only this run was used; its files were checked against the run's own MANIFEST.json - see the appendix) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications, release 2026-4 (October 09, 2026) - the attached `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf` |
| Test cases | [TC-010773](#tc-010773), [TC-011015](#tc-011015), [TC-011596](#tc-011596), [TC-011597](#tc-011597), [TC-011127](#tc-011127), [TC-011150](#tc-011150), [TC-010759](#tc-010759), [TC-010791](#tc-010791), [TC-011002](#tc-011002), [TC-013941](#tc-013941), [TC-011280](#tc-011280), [TC-010780](#tc-010780), [TC-010792](#tc-010792), [TC-010799](#tc-010799), [TC-011020](#tc-011020), [TC-011327](#tc-011327) |
| AI result | FAIL 15 · REVIEW 1 |
| Readiness | 10 `needs_client_input`, 5 `requires_review`, 1 `ready` |

- **TC** = test case: what the test says it will exercise (`test_cases.jsonl`, one test case per line).
- **TD** = test data: the request prepared for transmission to the host (`test_data/TD-TC-....json`).
- **DS** = data segment (Segment 100, 111, ...); **on the wire** = actually included in the transmitted request.
- **Element** = ATL105 data element (Chapter 13); **Table** = Variable Information table in Segment 111 (Appendix I).
- **FAIL** = must be fixed; **BLOCKED** = cannot run until a client or run-time value is supplied; **REVIEW** = to correct or to confirm with BUYPASS.

These are composition defects in the delivered test cases and test data, found by reading them against ATL105 - not observed production failures. No host transactions were executed for this review.

## What changed since the 27-11 run

The same validator (same ATL105 rules) was run on the 27-11 run (`mastercard_Credit_27_11_24`, 839 test cases, 1,440 test data files: FAIL 34 · BLOCKED 804 · REVIEW 1) and on this run (820 test cases, 1,413 test data files: FAIL 819 · REVIEW 1), so the counts below can be compared. Both runs are recorded in the ATL105 knowledge base (run keys `mastercard_Credit_27_11_24:main:20261127-171107-62a3bc` and `discover_network_credit:main:20261130-165656-71b39c`). A regenerated run changes test case ids, names and scenario numbers, so the defects are compared by kind.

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

| Id | Defect | Kind | 27-11 (839 TCs) | this run (820 TCs) | Change |
|---|---|---|---:|---:|---|
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | Test data defect | 28 | 28 | same |
| D-09 | A negative test breaks more than the one rule it is meant to break | Test data defect | 3 | 272 | more |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | Test data defect | 11 | 545 | more |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | Test data defect | 4 | 7 | more |
| C-03 | Test case marked 'ready' although its Terminal Identifier is a placeholder | Test case issue to correct | 0 | 1 | **new** |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | Test case issue to correct | 299 | 294 | fewer |
| Q-02 | Quote is on a different page than cited | Citation issue | 1 | 0 | **fixed** |
| Q-03 | Quote is not word-for-word | Citation issue | 44 | 49 | more |
| Q-04 | Citation or device checkpoint from an unrelated section or document | Citation issue | 51 | 51 | same |
| I-01 | Terminal Identifier is a generated placeholder | Awaiting client input / run-time value | 838 | 818 | fewer |
| I-04 | EMV chip data is generated, not from a card / simulator | Awaiting client input / run-time value | 243 | 243 | same |
| I-05 | Totals Request device versions are generated placeholders | Awaiting client input / run-time value | 74 | 74 | same |
| I-10 | Claimed table not in the test data yet - the test case lists it as client data to supply | Awaiting client input / run-time value | 0 | 8 | **new** |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | Awaiting client input / run-time value | 102 | 104 | more |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | To confirm with BUYPASS / SME | 49 | 51 | more |
| C-08 | Same request as another test case (difference only on the device / response side) | To confirm with BUYPASS / SME | 0 | 1 | **new** |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | To confirm with BUYPASS / SME | 95 | 94 | fewer |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | To confirm with BUYPASS / SME | 10 | 10 | same |
| S-05 | Other points to confirm | To confirm with BUYPASS / SME | 86 | 86 | same |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | To confirm with BUYPASS / SME | 8 | 8 | same |

New in this run: **I-10**, **C-08**, **C-03**. Gone: Q-02.

### Declared stand-in values

This run declares its run-time links and client values in `test_data_meta/<file>.meta.json` (`valueSubstitutions`), as its DELIVERY_CONTRACT.md describes: the test data carries a format-valid stand-in and the sidecar names what replaces it. 218 findings of checks that only compare the declared stand-in with the test case's placeholder (or with the original step) are reported as I-11 (run-time link) or I-12 (client value) - awaiting values, not defects (decision recorded in the knowledge base); each keeps the validator's own text. 107 findings on declared fields are kept as they are, because their check (format, presence, structure or test design) does not depend on the substituted value. The AI review checks one example of each kind ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part E).

| Validator finding | Rule | Declared as | Reported as | Findings |
|---|---|---|---|---:|
| D-09 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 191 |
| D-06 | `X_TD_DIFFERS_FROM_TC` | awaiting_client_value | I-12 | 27 |
| D-09 | `FIELD_2` | awaiting_client_value | D-09 (kept) | 97 |
| D-11 | `FIELD_2` | awaiting_client_value | D-11 (kept) | 10 |

## Defects in this sheet

**In the run** = test cases of the whole run (820) with the defect; **shown** = test cases of this sheet. Each defect section lists every affected test case of the run.

| Defect | In the run | Shown | Kind | Defect id | Priority |
|---|---:|---:|---|---|---|
| [1. Other negative tests that break a second rule besides the one under test](#d1) | 272 | 5 | Test data defect | D-09 (also in 27-11 (3 test cases)) | High |
| [2. Card read from the chip or stripe, but the card data is only an MMYY expiry](#d2) | 7 | 2 | Test data defect | D-13 (also in 27-11 (4 test cases)) | High |
| [3. Totals Request does not match the transactions of the flow](#d3) | 28 | 2 | Test data defect | D-01 (also in 27-11 (28 test cases)) | High |
| [4. The Terminal Identifier is a generated placeholder, yet the test cases are marked ready](#d4) | 818 | 15 | Awaiting client input / run-time value | I-01 (also in 27-11 (838 test cases)) | High |
| [5. Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)](#d5) | 545 | 10 | Test data defect | D-11 (also in 27-11 (11 test cases)) | High |
| [6. 'Different terminal' negative tests use a terminal BUYPASS does not know](#d6) | 51 | 1 | To confirm with BUYPASS / SME | C-07 (also in 27-11 (49 test cases)) | Medium |
| [7. Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed](#d7) | 10 | 1 | To confirm with BUYPASS / SME | S-05 (also in 27-11 (10 test cases)) | Medium |
| [8. EMV chip data is generated, not captured from a card or simulator](#d8) | 243 | 11 | Awaiting client input / run-time value | I-04 (also in 27-11 (243 test cases)) | Medium |
| [9. Expiry format for stored credentials (entry mode 10) not stated](#d9) | 94 | 3 | To confirm with BUYPASS / SME | S-01 (also in 27-11 (95 test cases)) | Medium |
| [10. Other points to confirm](#d10) | 76 | 2 | To confirm with BUYPASS / SME | S-05 (also in 27-11 (76 test cases)) | Medium |
| [11. Totals Request device versions are generated placeholders](#d11) | 74 | 4 | Awaiting client input / run-time value | I-05 (also in 27-11 (74 test cases)) | Medium |
| [12. Totals: Authorization Only (AO) bucket after the flow](#d12) | 10 | 2 | To confirm with BUYPASS / SME | S-02 (also in 27-11 (10 test cases)) | Medium |
| [13. Expected Response Code not stated for a step, or several codes accepted](#d13) | 294 | 2 | Test case issue to correct | C-04 (also in 27-11 (299 test cases)) | Medium |
| [14. Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)](#d14) | 104 | 1 | Awaiting client input / run-time value | I-12 (also in 27-11 (102 test cases)) | Medium |
| [15. Claimed table not in the test data yet - the test case lists it as client data to supply](#d15) | 8 | 1 | Awaiting client input / run-time value | I-10 (new in this run (0 test cases in 27-11)) | Medium |
| [16. Same request as another test case (difference only on the device / response side)](#d16) | 1 | 1 | To confirm with BUYPASS / SME | C-08 (new in this run (0 test cases in 27-11)) | Medium |
| [17. Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts](#d17) | 8 | 1 | To confirm with BUYPASS / SME | S-06 (also in 27-11 (8 test cases)) | Medium |
| [18. ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context](#d18) | 100 | 4 | Citation issue | Q-03 (also in 27-11 (95 test cases)) | Low |

<a id="d1"></a>

## Defect 1: Other negative tests that break a second rule besides the one under test

**Priority:** High · **Kind:** Test data defect · **Test cases:** 5 shown (272 in the run) · **Defect id:** D-09 (also in 27-11 (3 test cases))

<details><summary>All 272 test cases of the run with this defect (click to expand)</summary>

[TC-010773](#tc-010773), [TC-010774](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L16), [TC-010775](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L17), [TC-010776](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L18), [TC-010784](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L26), [TC-010785](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L27), [TC-010798](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L40), [TC-010816](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L58), [TC-010817](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L59), [TC-010818](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L60), [TC-010819](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L61), [TC-010828](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L70), [TC-010829](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L71), [TC-010840](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L82), [TC-010858](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L96), [TC-010859](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L97), [TC-010860](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L98), [TC-010861](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L99), [TC-010870](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L107), [TC-010871](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L108), [TC-010881](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L118), [TC-010898](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L131), [TC-010899](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L132), [TC-010900](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L133), [TC-010901](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L134), [TC-010909](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L141), [TC-010910](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L142), [TC-010920](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L152), [TC-010936](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L164), [TC-010937](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L165), [TC-010938](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L166), [TC-010939](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L167), [TC-010948](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L174), [TC-010949](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L175), [TC-010959](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L185), [TC-010976](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L197), [TC-010977](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L198), [TC-010978](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L199), [TC-010979](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L200), [TC-010987](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L207), [TC-010988](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L208), [TC-010998](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L218), [TC-011015](#tc-011015), [TC-011016](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L231), [TC-011017](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L232), [TC-011018](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L233), [TC-011028](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L243), [TC-011029](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L244), [TC-011039](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L253), [TC-011055](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L265), [TC-011056](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L266), [TC-011057](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L267), [TC-011058](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L268), [TC-011066](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L275), [TC-011067](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L276), [TC-011077](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L286), [TC-011082](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L291), [TC-011083](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L292), [TC-011084](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L293), [TC-011085](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L294), [TC-011089](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L298), [TC-011090](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L299), [TC-011094](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L303), [TC-011096](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L305), [TC-011097](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L306), [TC-011098](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L307), [TC-011099](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L308), [TC-011103](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L312), [TC-011104](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L313), [TC-011108](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L317), [TC-011110](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L319), [TC-011111](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L320), [TC-011112](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L321), [TC-011113](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L322), [TC-011124](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L333), [TC-011130](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L339), [TC-011131](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L340), [TC-011133](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L342), [TC-011134](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L343), [TC-011135](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L344), [TC-011136](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L345), [TC-011147](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L356), [TC-011153](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L362), [TC-011154](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L363), [TC-011158](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L367), [TC-011159](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L368), [TC-011160](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L369), [TC-011161](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L370), [TC-011170](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L379), [TC-011175](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L384), [TC-011176](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L385), [TC-011178](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L387), [TC-011179](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L388), [TC-011180](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L389), [TC-011181](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L390), [TC-011190](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L399), [TC-011195](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L404), [TC-011196](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L405), [TC-011198](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L407), [TC-011199](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L408), [TC-011200](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L409), [TC-011201](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L410), [TC-011210](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L419), [TC-011215](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L424), [TC-011216](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L425), [TC-011218](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L427), [TC-011219](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L428), [TC-011220](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L429), [TC-011221](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L430), [TC-011230](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L439), [TC-011235](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L444), [TC-011236](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L445), [TC-011238](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L447), [TC-011239](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L448), [TC-011240](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L449), [TC-011241](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L450), [TC-011250](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L459), [TC-011255](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L464), [TC-011256](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L465), [TC-011258](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L467), [TC-011259](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L468), [TC-011260](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L469), [TC-011261](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L470), [TC-011270](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L479), [TC-011275](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L484), [TC-011276](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L485), [TC-011278](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L487), [TC-011279](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L488), [TC-011280](#tc-011280), [TC-011281](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L490), [TC-011284](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L493), [TC-011289](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L498), [TC-011290](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L499), [TC-011301](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L510), [TC-011302](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L511), [TC-011303](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L512), [TC-011304](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L513), [TC-011305](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L514), [TC-011306](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L515), [TC-011308](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L517), [TC-011309](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L518), [TC-011310](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L519), [TC-011311](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L520), [TC-011314](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L523), [TC-011319](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L528), [TC-011320](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L529), [TC-011322](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L531), [TC-011323](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L532), [TC-011325](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L534), [TC-011329](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L538), [TC-011331](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L540), [TC-011332](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L541), [TC-011334](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L543), [TC-011338](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L547), [TC-011340](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L549), [TC-011341](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L550), [TC-011343](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L552), [TC-011346](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L555), [TC-011349](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L558), [TC-011350](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L559), [TC-011352](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L561), [TC-011355](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L564), [TC-011357](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L566), [TC-011358](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L567), [TC-011360](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L569), [TC-011363](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L572), [TC-011365](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L574), [TC-011366](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L575), [TC-011368](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L577), [TC-011371](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L580), [TC-011373](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L582), [TC-011374](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L583), [TC-011376](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L585), [TC-011379](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L588), [TC-011381](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L590), [TC-011382](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L591), [TC-011384](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L593), [TC-011387](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L596), [TC-011391](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L600), [TC-011395](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L604), [TC-011398](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L607), [TC-011401](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L610), [TC-011404](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L613), [TC-011407](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L616), [TC-011410](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L619), [TC-011413](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L622), [TC-011415](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L624), [TC-011417](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L626), [TC-011419](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L628), [TC-011421](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L630), [TC-011423](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L632), [TC-011425](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L634), [TC-011427](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L636), [TC-011429](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L638), [TC-011431](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L640), [TC-011433](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L642), [TC-011435](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L644), [TC-011437](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L646), [TC-011439](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L648), [TC-011441](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L650), [TC-011443](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L652), [TC-011445](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L654), [TC-011447](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L656), [TC-011449](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L658), [TC-011451](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L660), [TC-011452](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L661), [TC-011454](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L663), [TC-011455](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L664), [TC-011457](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L666), [TC-011458](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L667), [TC-011460](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L669), [TC-011461](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L670), [TC-011463](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L672), [TC-011464](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L673), [TC-011466](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L675), [TC-011468](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L677), [TC-011470](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L679), [TC-011472](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L681), [TC-011474](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L683), [TC-011476](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L685), [TC-011478](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L687), [TC-011488](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L697), [TC-011489](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L698), [TC-011491](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L700), [TC-011494](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L703), [TC-011495](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L704), [TC-011497](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L706), [TC-011500](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L709), [TC-011501](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L710), [TC-011502](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L711), [TC-011505](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L714), [TC-011506](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L715), [TC-011507](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L716), [TC-011510](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L719), [TC-011511](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L720), [TC-011512](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L721), [TC-011523](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L732), [TC-011524](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L733), [TC-011535](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L744), [TC-011536](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L745), [TC-011547](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L756), [TC-011548](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L757), [TC-011557](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L766), [TC-011558](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L767), [TC-011567](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L776), [TC-011568](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L777), [TC-011572](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L781), [TC-011573](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L782), [TC-011578](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L787), [TC-011579](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L788) and 22 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-010773](#tc-010773) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L15)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-010773.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010773.step1.purchase.json), [TD-TC-010773.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010773.step2.reversal.json) |
| [TC-011015](#tc-011015) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L230)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-011015.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011015.step1.purchase.json), [TD-TC-011015.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011015.step2.reversal.json) |
| [TC-011596](#tc-011596) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L805)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only Variable Information Indicator value not in its documented valid values → declined | Variable Information Indicator value not in its documented valid values | [TD-TC-011596.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011596.json) |
| [TC-011597](#tc-011597) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L806)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry Variable Information Indicator one byte over its documented maximum length (3) → declined | Variable Information Indicator one byte over its documented maximum length (3) | [TD-TC-011597.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011597.json) |
| [TC-011280](#tc-011280) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L489)) | `requires_review` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm) | Single rule broken: Mail/Phone Authorization Only -> Mail/Phone Purchase with Sequence Number not matching the original -> declined | [TD-TC-011280.step1.moto-auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011280.step1.moto-auth-only.json), [TD-TC-011280.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011280.step2.completion.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-010773 | 1 | [TD-TC-010773.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010773.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `6011821968912124` | Account Number is not valid |
| TC-010773 | 2 | [TD-TC-010773.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010773.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `6011821968912124` | Account Number is not valid |
| TC-011015 | 1 | [TD-TC-011015.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011015.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `6011102937042156` | Account Number is not valid |
| TC-011015 | 1 | [TD-TC-011015.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011015.step1.purchase.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-011015 | 2 | [TD-TC-011015.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011015.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `6011102937042156` | Account Number is not valid |
| TC-011015 | 2 | [TD-TC-011015.step2.reversal.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011015.step2.reversal.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-011596 | 1 | [TD-TC-011596.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011596.json#L14) → `Standard Message Data Segment → AccountNumber` | `6011272762999950` | Account Number is not valid |
| TC-011596 | 1 | [TD-TC-011596.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011596.json#L27) → `Variable Information Data Segment → Table 005 and Table 031` | `Table 005 = 398, Table 031 = 12` | The terminal is described two different ways in the same message |
| TC-011597 | 1 | [TD-TC-011597.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011597.json#L14) → `Standard Message Data Segment → AccountNumber` | `6011773442322943` | Account Number is not valid |
| TC-011280 | 1 | [TD-TC-011280.step1.moto-auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011280.step1.moto-auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `6011113371390969` | Account Number is not valid |
| TC-011280 | 2 | [TD-TC-011280.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011280.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | `6011113371390969` | Account Number is not valid |

### Expected behavior

- A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
- Add Table 056 sub-table 09 (MasterCard MIT/CIT category).
- Keep Table 005 = 398 and change Table 031 to 07, which means contactless magnetic stripe read (no contact or contactless chip). Use a separate RFID terminal, not the hybrid chip terminal used by the other test cases.

### Why this is a defect

- '6011821968912124' has BIN 601182, which is not in the MasterCard range.
- Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category).
- Table 005 '398' says: 39 entry on a terminal with code 8 (contactless magnetic stripe read capability), which Appendix J note 1 reserves for a terminal with a contactless magstripe reader and no chip. Table 031 '12' says: hybrid reader: contact chip and contactless chip, so the terminal has a chip reader. Both cannot be true for the same terminal: a chip-capable terminal must send 1 (not 8), and a terminal without a chip cannot be 12.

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
- Appendix I. Variable Information Data Layouts - Point-of-Service Terminal Capability Codes (Table 031), PDF p.569 (printed Appendix I-20): "12 = Hybrid Integrated Circuit Card Reader (Contact Chip & Contactless Chip) Capabilities" ([ATL105 text line 30435](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30435))
- Appendix I. Variable Information Data Layouts - Point-of-Service Terminal Capability Codes (Table 031), PDF p.569 (printed Appendix I-20): "07 = Contactless magnetic stripe read capability (no contact or contactless chip capability)" ([ATL105 text line 30432](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30432))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.639 (printed Appendix J-2): "If a Contactless MSR is attached to the POS device and it has no chip capability, then all transactions will use Terminal PIN Entry Capability Mode code 8" ([ATL105 text line 34811](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34811))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.639 (printed Appendix J-2): "8 Contactless Magnetic Stripe Read Capability" ([ATL105 text line 34808](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34808))
- Appendix J. Valid Point-of-Service Entry Mode Codes, PDF p.639 (printed Appendix J-2): "For EMV Contact and Contactless the valid PIN Entry Capability Mode code is 1 and not 8." ([ATL105 text line 34813](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34813))
- Appendix I. Variable Information Data Layouts - Point-of-Service Terminal Capability Codes (Table 031), PDF p.569 (printed Appendix I-20): "Once certified, the respective terminal capability values do not change regardless of the POS Entry Mode." ([ATL105 text line 30422](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L30422))

**Test data excerpt - [TC-010773](#tc-010773), step 1, `TD-TC-010773.step1.purchase.json` (selected fields, actual then expected):**

```jsonc
// actual - line 14
"AccountNumber": "6011821968912124",
// expected
"AccountNumber": "6011821968912124",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
```

<a id="d2"></a>

## Defect 2: Card read from the chip or stripe, but the card data is only an MMYY expiry

**Priority:** High · **Kind:** Test data defect · **Test cases:** 2 shown (7 in the run) · **Defect id:** D-13 (also in 27-11 (4 test cases))

<details><summary>All 7 test cases of the run with this defect (click to expand)</summary>

[TC-011596](#tc-011596), [TC-011597](#tc-011597), [TC-011606](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L814), [TC-011607](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L815), [TC-011608](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L816), [TC-011611](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L819), [TC-011612](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L820)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-011596](#tc-011596) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L805)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only Variable Information Indicator value not in its documented valid values → declined | Variable Information Indicator value not in its documented valid values | [TD-TC-011596.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011596.json) |
| [TC-011597](#tc-011597) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L806)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry Variable Information Indicator one byte over its documented maximum length (3) → declined | Variable Information Indicator one byte over its documented maximum length (3) | [TD-TC-011597.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011597.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-011596 | 1 | [TD-TC-011596.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011596.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0927` | Card Discretionary Block Data is not valid |
| TC-011597 | 1 | [TD-TC-011597.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011597.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `0432` | Card Discretionary Block Data is not valid |

### Expected behavior

- `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.

### Why this is a defect

- '0927' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.

**BA explanation:** "Table 005 says the card was read (chip or magnetic stripe), so ATL105 expects the track data after the '=' (expiry YYMM, service code, discretionary data). The request sends only a 4-digit MMYY expiry, as for a keyed card - the message contradicts itself."

### Acceptance criteria

- A read card sends its Track 2 (equivalent) data after the '=' in Card Discretionary Block Data, or the test uses a keyed entry mode when only the expiry is known.

**Specification reference (ATL105, word for word):**

- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.371 (printed 13-31): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." ([ATL105 text line 21712](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21712))
- Element 12 Card Discretionary Block Data (Chapter 13), PDF p.371 (printed 13-31): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ([ATL105 text line 21710](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21710))

**Test data excerpt - [TC-011596](#tc-011596), step 1, `TD-TC-011596.json` (selected fields, actual then expected):**

```jsonc
// actual - line 7
"SegmentLength": "072",
// expected
"SegmentLength": "072",  // D-13/I-01: recalculate: 055 + length of the track data + length of the real Terminal Identifier
// actual - line 15
"CardDiscretionaryBlockData": "0927",
// expected
"CardDiscretionaryBlockData": "<Track 2 data after '=': 2709 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 2709 (YYMM), service code, discretionary data - from the client's test card
```

<a id="d3"></a>

## Defect 3: Totals Request does not match the transactions of the flow

**Priority:** High · **Kind:** Test data defect · **Test cases:** 2 shown (28 in the run) · **Defect id:** D-01 (also in 27-11 (28 test cases))

<details><summary>All 28 test cases of the run with this defect (click to expand)</summary>

[TC-011127](#tc-011127), [TC-011128](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L337), [TC-011150](#tc-011150), [TC-011151](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L360), [TC-011173](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L382), [TC-011174](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L383), [TC-011193](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L402), [TC-011194](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L403), [TC-011213](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L422), [TC-011214](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L423), [TC-011233](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L442), [TC-011234](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L443), [TC-011253](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L462), [TC-011254](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L463), [TC-011273](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L482), [TC-011274](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L483), [TC-011287](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L496), [TC-011288](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L497), [TC-011317](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L526), [TC-011318](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L527), [TC-011326](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L535), [TC-011335](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L544), [TC-011344](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L553), [TC-011353](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L562), [TC-011361](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L570), [TC-011369](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L578), [TC-011377](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L586), [TC-011385](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L594)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-011127](#tc-011127) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L336)) | `requires_review` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-011127.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step1.auth-only.json), [TD-TC-011127.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step2.completion.json), [TD-TC-011127.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step3.totals.json) |
| [TC-011150](#tc-011150) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L359)) | `requires_review` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-011150.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step1.auth-only.json), [TD-TC-011150.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step2.completion.json), [TD-TC-011150.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-011127 | 3 | [TD-TC-011127.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |
| TC-011150 | 3 | [TD-TC-011150.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step3.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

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

**Test data excerpt - [TC-011127](#tc-011127), step 3, `TD-TC-011127.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d4"></a>

## Defect 4: The Terminal Identifier is a generated placeholder, yet the test cases are marked ready

**Priority:** High · **Kind:** Awaiting client input / run-time value · **Test cases:** 15 shown (818 in the run) · **Defect id:** I-01 (also in 27-11 (838 test cases))

<details><summary>All 818 test cases of the run with this defect (click to expand)</summary>

[TC-010759](#tc-010759), [TC-010760](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L2), [TC-010761](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L3), [TC-010762](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L4), [TC-010763](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L5), [TC-010764](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L6), [TC-010765](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L7), [TC-010766](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L8), [TC-010767](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L9), [TC-010768](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L10), [TC-010769](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L11), [TC-010770](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L12), [TC-010771](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L13), [TC-010772](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L14), [TC-010773](#tc-010773), [TC-010774](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L16), [TC-010775](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L17), [TC-010776](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L18), [TC-010777](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L19), [TC-010778](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L20), [TC-010779](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L21), [TC-010780](#tc-010780), [TC-010781](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L23), [TC-010782](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L24), [TC-010783](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L25), [TC-010784](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L26), [TC-010785](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L27), [TC-010786](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L28), [TC-010787](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L29), [TC-010788](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L30), [TC-010789](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L31), [TC-010790](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L32), [TC-010791](#tc-010791), [TC-010792](#tc-010792), [TC-010793](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L35), [TC-010794](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L36), [TC-010795](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L37), [TC-010796](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L38), [TC-010797](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L39), [TC-010798](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L40), [TC-010799](#tc-010799), [TC-010800](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L42), [TC-010801](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L43), [TC-010802](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L44), [TC-010803](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L45), [TC-010804](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L46), [TC-010805](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L47), [TC-010806](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L48), [TC-010807](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L49), [TC-010808](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L50), [TC-010809](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L51), [TC-010810](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L52), [TC-010811](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L53), [TC-010812](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L54), [TC-010813](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L55), [TC-010814](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L56), [TC-010815](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L57), [TC-010816](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L58), [TC-010817](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L59), [TC-010818](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L60), [TC-010819](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L61), [TC-010820](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L62), [TC-010821](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L63), [TC-010822](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L64), [TC-010823](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L65), [TC-010824](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L66), [TC-010825](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L67), [TC-010826](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L68), [TC-010827](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L69), [TC-010828](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L70), [TC-010829](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L71), [TC-010830](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L72), [TC-010831](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L73), [TC-010832](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L74), [TC-010833](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L75), [TC-010834](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L76), [TC-010835](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L77), [TC-010836](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L78), [TC-010837](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L79), [TC-010838](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L80), [TC-010839](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L81), [TC-010840](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L82), [TC-010841](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L83), [TC-010842](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L84), [TC-010843](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L85), [TC-010844](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L86), [TC-010845](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L87), [TC-010847](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L88), [TC-010848](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L89), [TC-010849](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L90), [TC-010850](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L91), [TC-010852](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L92), [TC-010853](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L93), [TC-010854](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L94), [TC-010855](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L95), [TC-010858](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L96), [TC-010859](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L97), [TC-010860](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L98), [TC-010861](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L99), [TC-010862](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L100), [TC-010864](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L101), [TC-010865](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L102), [TC-010866](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L103), [TC-010867](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L104), [TC-010868](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L105), [TC-010869](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L106), [TC-010870](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L107), [TC-010871](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L108), [TC-010872](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L109), [TC-010873](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L110), [TC-010874](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L111), [TC-010875](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L112), [TC-010876](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L113), [TC-010877](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L114), [TC-010878](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L115), [TC-010879](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L116), [TC-010880](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L117), [TC-010881](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L118), [TC-010882](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L119), [TC-010883](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L120), [TC-010884](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L121), [TC-010885](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L122), [TC-010887](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L123), [TC-010888](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L124), [TC-010889](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L125), [TC-010890](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L126), [TC-010892](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L127), [TC-010893](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L128), [TC-010894](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L129), [TC-010895](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L130), [TC-010898](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L131), [TC-010899](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L132), [TC-010900](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L133), [TC-010901](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L134), [TC-010902](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L135), [TC-010904](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L136), [TC-010905](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L137), [TC-010906](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L138), [TC-010907](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L139), [TC-010908](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L140), [TC-010909](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L141), [TC-010910](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L142), [TC-010911](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L143), [TC-010912](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L144), [TC-010913](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L145), [TC-010914](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L146), [TC-010915](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L147), [TC-010916](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L148), [TC-010917](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L149), [TC-010918](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L150), [TC-010919](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L151), [TC-010920](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L152), [TC-010921](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L153), [TC-010922](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L154), [TC-010923](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L155), [TC-010925](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L156), [TC-010926](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L157), [TC-010927](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L158), [TC-010928](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L159), [TC-010930](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L160), [TC-010931](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L161), [TC-010932](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L162), [TC-010933](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L163), [TC-010936](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L164), [TC-010937](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L165), [TC-010938](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L166), [TC-010939](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L167), [TC-010940](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L168), [TC-010942](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L169), [TC-010944](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L170), [TC-010945](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L171), [TC-010946](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L172), [TC-010947](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L173), [TC-010948](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L174), [TC-010949](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L175), [TC-010950](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L176), [TC-010951](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L177), [TC-010952](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L178), [TC-010953](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L179), [TC-010954](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L180), [TC-010955](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L181), [TC-010956](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L182), [TC-010957](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L183), [TC-010958](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L184), [TC-010959](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L185), [TC-010960](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L186), [TC-010961](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L187), [TC-010963](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L188), [TC-010965](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L189), [TC-010966](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L190), [TC-010967](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L191), [TC-010968](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L192), [TC-010970](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L193), [TC-010971](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L194), [TC-010972](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L195), [TC-010973](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L196), [TC-010976](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L197), [TC-010977](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L198), [TC-010978](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L199), [TC-010979](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L200), [TC-010980](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L201), [TC-010982](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L202), [TC-010983](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L203), [TC-010984](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L204), [TC-010985](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L205), [TC-010986](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L206), [TC-010987](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L207), [TC-010988](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L208), [TC-010989](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L209), [TC-010990](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L210), [TC-010991](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L211), [TC-010992](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L212), [TC-010993](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L213), [TC-010994](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L214), [TC-010995](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L215), [TC-010996](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L216), [TC-010997](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L217), [TC-010998](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L218), [TC-010999](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L219), [TC-011000](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L220), [TC-011002](#tc-011002), [TC-011004](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L222), [TC-011005](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L223), [TC-011006](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L224), [TC-011007](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L225), [TC-011009](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L226), [TC-011010](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L227), [TC-011011](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L228), [TC-011012](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L229), [TC-011015](#tc-011015), [TC-011016](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L231), [TC-011017](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L232), [TC-011018](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L233), [TC-011019](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L234), [TC-011020](#tc-011020), [TC-011021](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L236), [TC-011022](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L237), [TC-011023](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L238), [TC-011024](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L239), [TC-011025](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L240), [TC-011026](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L241), [TC-011027](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L242), [TC-011028](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L243), [TC-011029](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L244), [TC-011030](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L245), [TC-011031](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L246), [TC-011032](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L247), [TC-011033](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L248), [TC-011034](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L249), [TC-011035](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L250) and 568 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-010773](#tc-010773) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L15)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-010773.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010773.step1.purchase.json), [TD-TC-010773.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010773.step2.reversal.json) |
| [TC-011015](#tc-011015) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L230)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-011015.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011015.step1.purchase.json), [TD-TC-011015.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011015.step2.reversal.json) |
| [TC-011596](#tc-011596) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L805)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only Variable Information Indicator value not in its documented valid values → declined | Variable Information Indicator value not in its documented valid values | [TD-TC-011596.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011596.json) |
| [TC-011597](#tc-011597) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L806)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry Variable Information Indicator one byte over its documented maximum length (3) → declined | Variable Information Indicator one byte over its documented maximum length (3) | [TD-TC-011597.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011597.json) |
| [TC-011127](#tc-011127) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L336)) | `requires_review` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-011127.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step1.auth-only.json), [TD-TC-011127.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step2.completion.json), [TD-TC-011127.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step3.totals.json) |
| [TC-011150](#tc-011150) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L359)) | `requires_review` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-011150.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step1.auth-only.json), [TD-TC-011150.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step2.completion.json), [TD-TC-011150.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step3.totals.json) |
| [TC-010759](#tc-010759) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-010759.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010759.json) |
| [TC-010791](#tc-010791) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L33)) | `requires_review` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-010791.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010791.step1.purchase.json), [TD-TC-010791.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010791.step2.totals.json) |
| [TC-011002](#tc-011002) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L221)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-011002.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011002.json) |
| [TC-011280](#tc-011280) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L489)) | `requires_review` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm) | Single rule broken: Mail/Phone Authorization Only -> Mail/Phone Purchase with Sequence Number not matching the original -> declined | [TD-TC-011280.step1.moto-auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011280.step1.moto-auth-only.json), [TD-TC-011280.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011280.step2.completion.json) |
| [TC-010780](#tc-010780) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L22)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved | Valid flow: Purchase/Capture -> Purchase Reversal | [TD-TC-010780.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010780.step1.purchase.json), [TD-TC-010780.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010780.step2.reversal.json) |
| [TC-010792](#tc-010792) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L34)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture on a POS terminal with online pin → approved | Interaction (pairwise): Purchase/Capture on a POS terminal with online pin | [TD-TC-010792.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010792.json) |
| + 3 more: [TC-010799](#tc-010799), [TC-011020](#tc-011020), [TC-011327](#tc-011327) | | | | |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-010773 | - | [TD-TC-010773.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010773.step1.purchase.json#L9), [TD-TC-010773.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010773.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-011015 | - | [TD-TC-011015.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011015.step1.purchase.json#L9), [TD-TC-011015.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011015.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-011596 | - | [TD-TC-011596.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011596.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-011597 | - | [TD-TC-011597.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011597.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-011127 | - | [TD-TC-011127.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step1.auth-only.json#L9), [TD-TC-011127.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-011150 | - | [TD-TC-011150.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step1.auth-only.json#L9), [TD-TC-011150.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-010759 | - | [TD-TC-010759.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010759.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-010791 | - | [TD-TC-010791.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010791.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-011002 | - | [TD-TC-011002.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011002.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-011280 | - | [TD-TC-011280.step1.moto-auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011280.step1.moto-auth-only.json#L9), [TD-TC-011280.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011280.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-010780 | - | [TD-TC-010780.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010780.step1.purchase.json#L9), [TD-TC-010780.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010780.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-010792 | - | [TD-TC-010792.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010792.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-010799 | - | [TD-TC-010799.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010799.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-011020 | - | [TD-TC-011020.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011020.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |
| TC-011327 | - | [TD-TC-011327.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011327.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | `JX41894821001` | The Terminal Identifier is a placeholder |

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

**Test data excerpt - [TC-010773](#tc-010773), step 1, `TD-TC-010773.step1.purchase.json` (selected fields, actual then expected):**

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

**Priority:** High · **Kind:** Test data defect · **Test cases:** 10 shown (545 in the run) · **Defect id:** D-11 (also in 27-11 (11 test cases))

<details><summary>All 545 test cases of the run with this defect (click to expand)</summary>

[TC-010759](#tc-010759), [TC-010760](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L2), [TC-010761](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L3), [TC-010762](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L4), [TC-010763](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L5), [TC-010764](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L6), [TC-010765](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L7), [TC-010766](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L8), [TC-010767](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L9), [TC-010768](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L10), [TC-010769](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L11), [TC-010770](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L12), [TC-010771](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L13), [TC-010772](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L14), [TC-010777](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L19), [TC-010778](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L20), [TC-010779](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L21), [TC-010780](#tc-010780), [TC-010781](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L23), [TC-010782](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L24), [TC-010783](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L25), [TC-010786](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L28), [TC-010787](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L29), [TC-010788](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L30), [TC-010789](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L31), [TC-010790](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L32), [TC-010791](#tc-010791), [TC-010792](#tc-010792), [TC-010793](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L35), [TC-010794](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L36), [TC-010795](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L37), [TC-010796](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L38), [TC-010797](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L39), [TC-010799](#tc-010799), [TC-010800](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L42), [TC-010801](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L43), [TC-010802](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L44), [TC-010803](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L45), [TC-010804](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L46), [TC-010805](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L47), [TC-010806](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L48), [TC-010807](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L49), [TC-010808](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L50), [TC-010809](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L51), [TC-010810](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L52), [TC-010811](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L53), [TC-010812](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L54), [TC-010813](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L55), [TC-010814](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L56), [TC-010815](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L57), [TC-010820](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L62), [TC-010821](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L63), [TC-010822](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L64), [TC-010823](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L65), [TC-010824](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L66), [TC-010825](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L67), [TC-010826](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L68), [TC-010827](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L69), [TC-010830](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L72), [TC-010831](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L73), [TC-010832](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L74), [TC-010833](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L75), [TC-010834](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L76), [TC-010835](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L77), [TC-010836](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L78), [TC-010837](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L79), [TC-010838](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L80), [TC-010839](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L81), [TC-010841](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L83), [TC-010842](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L84), [TC-010843](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L85), [TC-010844](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L86), [TC-010845](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L87), [TC-010847](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L88), [TC-010848](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L89), [TC-010849](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L90), [TC-010850](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L91), [TC-010852](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L92), [TC-010853](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L93), [TC-010854](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L94), [TC-010855](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L95), [TC-010862](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L100), [TC-010864](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L101), [TC-010865](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L102), [TC-010866](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L103), [TC-010867](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L104), [TC-010868](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L105), [TC-010869](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L106), [TC-010872](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L109), [TC-010873](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L110), [TC-010874](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L111), [TC-010875](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L112), [TC-010876](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L113), [TC-010877](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L114), [TC-010878](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L115), [TC-010879](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L116), [TC-010880](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L117), [TC-010882](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L119), [TC-010883](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L120), [TC-010884](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L121), [TC-010885](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L122), [TC-010887](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L123), [TC-010888](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L124), [TC-010889](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L125), [TC-010890](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L126), [TC-010892](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L127), [TC-010893](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L128), [TC-010894](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L129), [TC-010895](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L130), [TC-010902](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L135), [TC-010904](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L136), [TC-010905](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L137), [TC-010906](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L138), [TC-010907](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L139), [TC-010908](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L140), [TC-010911](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L143), [TC-010912](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L144), [TC-010913](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L145), [TC-010914](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L146), [TC-010915](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L147), [TC-010916](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L148), [TC-010917](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L149), [TC-010918](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L150), [TC-010919](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L151), [TC-010921](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L153), [TC-010922](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L154), [TC-010923](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L155), [TC-010925](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L156), [TC-010926](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L157), [TC-010927](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L158), [TC-010928](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L159), [TC-010930](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L160), [TC-010931](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L161), [TC-010932](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L162), [TC-010933](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L163), [TC-010940](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L168), [TC-010942](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L169), [TC-010944](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L170), [TC-010945](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L171), [TC-010946](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L172), [TC-010947](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L173), [TC-010950](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L176), [TC-010951](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L177), [TC-010952](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L178), [TC-010953](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L179), [TC-010954](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L180), [TC-010955](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L181), [TC-010956](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L182), [TC-010957](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L183), [TC-010958](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L184), [TC-010960](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L186), [TC-010961](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L187), [TC-010963](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L188), [TC-010965](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L189), [TC-010966](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L190), [TC-010967](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L191), [TC-010968](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L192), [TC-010970](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L193), [TC-010971](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L194), [TC-010972](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L195), [TC-010973](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L196), [TC-010980](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L201), [TC-010982](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L202), [TC-010983](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L203), [TC-010984](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L204), [TC-010985](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L205), [TC-010986](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L206), [TC-010989](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L209), [TC-010990](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L210), [TC-010991](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L211), [TC-010992](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L212), [TC-010993](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L213), [TC-010994](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L214), [TC-010995](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L215), [TC-010996](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L216), [TC-010997](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L217), [TC-010999](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L219), [TC-011000](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L220), [TC-011002](#tc-011002), [TC-011004](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L222), [TC-011005](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L223), [TC-011006](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L224), [TC-011007](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L225), [TC-011009](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L226), [TC-011010](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L227), [TC-011011](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L228), [TC-011012](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L229), [TC-011019](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L234), [TC-011020](#tc-011020), [TC-011021](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L236), [TC-011022](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L237), [TC-011023](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L238), [TC-011024](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L239), [TC-011025](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L240), [TC-011026](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L241), [TC-011027](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L242), [TC-011030](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L245), [TC-011031](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L246), [TC-011032](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L247), [TC-011033](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L248), [TC-011034](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L249), [TC-011035](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L250), [TC-011036](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L251), [TC-011037](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L252), [TC-011040](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L254), [TC-011041](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L255), [TC-011042](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L256), [TC-011044](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L257), [TC-011045](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L258), [TC-011046](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L259), [TC-011047](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L260), [TC-011049](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L261), [TC-011050](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L262), [TC-011051](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L263), [TC-011052](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L264), [TC-011059](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L269), [TC-011061](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L270), [TC-011062](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L271), [TC-011063](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L272), [TC-011064](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L273), [TC-011065](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L274), [TC-011068](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L277), [TC-011069](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L278), [TC-011070](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L279), [TC-011071](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L280), [TC-011072](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L281), [TC-011073](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L282), [TC-011074](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L283), [TC-011075](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L284), [TC-011076](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L285), [TC-011078](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L287), [TC-011079](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L288), [TC-011080](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L289), [TC-011081](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L290), [TC-011086](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L295), [TC-011087](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L296), [TC-011088](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L297), [TC-011091](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L300), [TC-011092](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L301), [TC-011093](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L302), [TC-011095](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L304), [TC-011100](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L309), [TC-011101](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L310), [TC-011102](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L311), [TC-011105](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L314), [TC-011106](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L315), [TC-011107](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L316), [TC-011109](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L318), [TC-011114](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L323), [TC-011115](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L324) and 295 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-011127](#tc-011127) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L336)) | `requires_review` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-011127.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step1.auth-only.json), [TD-TC-011127.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step2.completion.json), [TD-TC-011127.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step3.totals.json) |
| [TC-011150](#tc-011150) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L359)) | `requires_review` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-011150.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step1.auth-only.json), [TD-TC-011150.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step2.completion.json), [TD-TC-011150.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step3.totals.json) |
| [TC-010759](#tc-010759) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-010759.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010759.json) |
| [TC-010791](#tc-010791) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L33)) | `requires_review` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-010791.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010791.step1.purchase.json), [TD-TC-010791.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010791.step2.totals.json) |
| [TC-011002](#tc-011002) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L221)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-011002.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011002.json) |
| [TC-010780](#tc-010780) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L22)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved | Valid flow: Purchase/Capture -> Purchase Reversal | [TD-TC-010780.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010780.step1.purchase.json), [TD-TC-010780.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010780.step2.reversal.json) |
| [TC-010792](#tc-010792) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L34)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture on a POS terminal with online pin → approved | Interaction (pairwise): Purchase/Capture on a POS terminal with online pin | [TD-TC-010792.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010792.json) |
| [TC-010799](#tc-010799) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L41)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Name Verification Service (NVS) Information, response table checked → approved | Response / oracle check: Purchase/Capture sending Table 034 Name Verification Service (NVS) Information -> response table checked | [TD-TC-010799.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010799.json) |
| [TC-011020](#tc-011020) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L235)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture with cvv2 = true → approved | Decision table: Purchase/Capture with cvv2 = true | [TD-TC-011020.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011020.json) |
| [TC-011327](#tc-011327) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L536)) | `requires_review` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-011327.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011327.step1.return.json), [TD-TC-011327.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011327.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-011127 | 1 | [TD-TC-011127.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `6011852176754164` | Account Number is not valid |
| TC-011127 | 2 | [TD-TC-011127.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | `6011852176754164` | Account Number is not valid |
| TC-011127 | 3 | [TD-TC-011127.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | `DS  ` | Card Label (Totals) is not valid |
| TC-011150 | 1 | [TD-TC-011150.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | `6011211795728606` | Account Number is not valid |
| TC-011150 | 2 | [TD-TC-011150.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | `6011211795728606` | Account Number is not valid |
| TC-011150 | 3 | [TD-TC-011150.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | `DS  ` | Card Label (Totals) is not valid |
| TC-010759 | 1 | [TD-TC-010759.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010759.json#L14) → `Standard Message Data Segment → AccountNumber` | `6011732442251890` | Account Number is not valid |
| TC-010791 | 1 | [TD-TC-010791.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010791.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `6011200466338597` | Account Number is not valid |
| TC-010791 | 2 | [TD-TC-010791.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010791.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `DS  ` | Card Label (Totals) is not valid |
| TC-011002 | 1 | [TD-TC-011002.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011002.json#L14) → `Standard Message Data Segment → AccountNumber` | `6011739783705699` | Account Number is not valid |
| TC-011002 | 1 | [TD-TC-011002.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011002.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049` | The Credential on File indicators are missing |
| TC-010780 | 1 | [TD-TC-010780.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010780.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | `6011413061414982` | Account Number is not valid |
| TC-010780 | 2 | [TD-TC-010780.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010780.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | `6011413061414982` | Account Number is not valid |
| TC-010792 | 1 | [TD-TC-010792.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010792.json#L14) → `Standard Message Data Segment → AccountNumber` | `6011732442251890` | Account Number is not valid |
| TC-010799 | 1 | [TD-TC-010799.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010799.json#L14) → `Standard Message Data Segment → AccountNumber` | `6011732442251890` | Account Number is not valid |
| TC-011020 | 1 | [TD-TC-011020.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011020.json#L14) → `Standard Message Data Segment → AccountNumber` | `6011739783705699` | Account Number is not valid |
| TC-011020 | 1 | [TD-TC-011020.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011020.json#L27) → `Variable Information Data Segment` | `tables sent: 005, 031, 030, 032, 049, 004` | The Credential on File indicators are missing |
| TC-011327 | 1 | [TD-TC-011327.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011327.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | `6011159098110503` | Account Number is not valid |
| TC-011327 | 2 | [TD-TC-011327.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011327.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | `DS  ` | Card Label (Totals) is not valid |

### Expected behavior

- A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
- A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
- Add Table 056 sub-table 09 (MasterCard MIT/CIT category).

### Why this is a defect

- '6011852176754164' has BIN 601185, which is not in the MasterCard range.
- 'DS  ' is not the CC bucket of a MasterCard Credit card.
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

**Test data excerpt - [TC-011127](#tc-011127), step 1, `TD-TC-011127.step1.auth-only.json` (selected fields, actual then expected):**

```jsonc
// actual - line 14
"AccountNumber": "6011852176754164",
// expected
"AccountNumber": "6011852176754164",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
```

<a id="d6"></a>

## Defect 6: 'Different terminal' negative tests use a terminal BUYPASS does not know

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (51 in the run) · **Defect id:** C-07 (also in 27-11 (49 test cases))

<details><summary>All 51 test cases of the run with this defect (click to expand)</summary>

[TC-010774](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L16), [TC-010776](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L18), [TC-010817](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L59), [TC-010819](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L61), [TC-010859](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L97), [TC-010861](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L99), [TC-010899](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L132), [TC-010901](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L134), [TC-010937](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L165), [TC-010939](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L167), [TC-010977](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L198), [TC-010979](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L200), [TC-011016](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L231), [TC-011018](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L233), [TC-011056](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L266), [TC-011058](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L268), [TC-011083](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L292), [TC-011085](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L294), [TC-011097](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L306), [TC-011099](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L308), [TC-011111](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L320), [TC-011113](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L322), [TC-011134](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L343), [TC-011136](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L345), [TC-011159](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L368), [TC-011161](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L370), [TC-011179](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L388), [TC-011181](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L390), [TC-011199](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L408), [TC-011201](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L410), [TC-011219](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L428), [TC-011221](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L430), [TC-011239](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L448), [TC-011241](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L450), [TC-011259](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L468), [TC-011261](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L470), [TC-011279](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L488), [TC-011281](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L490), [TC-011309](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L518), [TC-011311](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L520), [TC-011323](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L532), [TC-011332](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L541), [TC-011341](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L550), [TC-011350](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L559), [TC-011358](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L567), [TC-011366](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L575), [TC-011374](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L583), [TC-011382](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L591), [TC-013941](#tc-013941), [TC-011600](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L809), [TC-011601](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L810)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-013941](#tc-013941) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L807)) | `ready` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return required Standard Message Data Segment omitted → declined | required segment 100 Standard Message Data Segment omitted | [TD-TC-013941.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-013941.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-013941 | 1 | [TD-TC-013941.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-013941.json) → `Standard Message Data Segment → TerminalIdentifier` | `None` | The 'different terminal' is a generated value not set up at BUYPASS |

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

[TC-011280](#tc-011280), [TC-011281](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L490), [TC-011283](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L492), [TC-011287](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L496), [TC-011289](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L498), [TC-011310](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L519), [TC-011311](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L520), [TC-011313](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L522), [TC-011317](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L526), [TC-011319](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L528)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-011280](#tc-011280) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L489)) | `requires_review` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm) | Single rule broken: Mail/Phone Authorization Only -> Mail/Phone Purchase with Sequence Number not matching the original -> declined | [TD-TC-011280.step1.moto-auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011280.step1.moto-auth-only.json), [TD-TC-011280.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011280.step2.completion.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-011280 | 2 | [TD-TC-011280.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011280.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | `6020` | Completion of a Mail/Phone Authorization Only: Transaction Type to confirm |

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

**Test data excerpt - [TC-011280](#tc-011280), step 2, `TD-TC-011280.step2.completion.json` (selected fields, actual then expected):**

```jsonc
// actual - line 10
"PromptCode": {
// expected
"PromptCode": {  // S-05: Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0.
```

<a id="d8"></a>

## Defect 8: EMV chip data is generated, not captured from a card or simulator

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 11 shown (243 in the run) · **Defect id:** I-04 (also in 27-11 (243 test cases))

<details><summary>All 243 test cases of the run with this defect (click to expand)</summary>

[TC-010759](#tc-010759), [TC-010760](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L2), [TC-010761](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L3), [TC-010762](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L4), [TC-010763](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L5), [TC-010764](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L6), [TC-010765](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L7), [TC-010766](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L8), [TC-010767](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L9), [TC-010768](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L10), [TC-010769](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L11), [TC-010770](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L12), [TC-010771](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L13), [TC-010772](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L14), [TC-010773](#tc-010773), [TC-010774](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L16), [TC-010775](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L17), [TC-010776](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L18), [TC-010777](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L19), [TC-010778](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L20), [TC-010779](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L21), [TC-010780](#tc-010780), [TC-010781](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L23), [TC-010782](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L24), [TC-010783](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L25), [TC-010784](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L26), [TC-010785](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L27), [TC-010786](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L28), [TC-010787](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L29), [TC-010788](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L30), [TC-010789](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L31), [TC-010790](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L32), [TC-010791](#tc-010791), [TC-010792](#tc-010792), [TC-010793](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L35), [TC-010794](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L36), [TC-010795](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L37), [TC-010796](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L38), [TC-010797](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L39), [TC-010798](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L40), [TC-010799](#tc-010799), [TC-010800](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L42), [TC-010801](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L43), [TC-010802](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L44), [TC-010803](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L45), [TC-010804](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L46), [TC-010805](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L47), [TC-010806](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L48), [TC-010807](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L49), [TC-010808](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L50), [TC-010809](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L51), [TC-010810](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L52), [TC-010811](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L53), [TC-010812](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L54), [TC-010813](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L55), [TC-010814](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L56), [TC-010815](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L57), [TC-010816](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L58), [TC-010817](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L59), [TC-010818](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L60), [TC-010819](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L61), [TC-010820](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L62), [TC-010821](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L63), [TC-010822](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L64), [TC-010823](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L65), [TC-010824](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L66), [TC-010825](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L67), [TC-010826](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L68), [TC-010827](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L69), [TC-010828](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L70), [TC-010829](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L71), [TC-010830](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L72), [TC-010831](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L73), [TC-010832](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L74), [TC-010833](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L75), [TC-010834](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L76), [TC-010835](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L77), [TC-010836](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L78), [TC-010837](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L79), [TC-010838](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L80), [TC-010839](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L81), [TC-010840](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L82), [TC-010841](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L83), [TC-010842](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L84), [TC-010843](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L85), [TC-011109](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L318), [TC-011110](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L319), [TC-011111](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L320), [TC-011112](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L321), [TC-011113](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L322), [TC-011114](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L323), [TC-011115](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L324), [TC-011116](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L325), [TC-011117](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L326), [TC-011118](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L327), [TC-011119](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L328), [TC-011120](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L329), [TC-011121](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L330), [TC-011122](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L331), [TC-011123](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L332), [TC-011124](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L333), [TC-011125](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L334), [TC-011126](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L335), [TC-011127](#tc-011127), [TC-011128](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L337), [TC-011129](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L338), [TC-011130](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L339), [TC-011131](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L340), [TC-011132](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L341), [TC-011133](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L342), [TC-011134](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L343), [TC-011135](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L344), [TC-011136](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L345), [TC-011137](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L346), [TC-011138](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L347), [TC-011139](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L348), [TC-011140](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L349), [TC-011141](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L350), [TC-011142](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L351), [TC-011143](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L352), [TC-011144](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L353), [TC-011145](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L354), [TC-011146](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L355), [TC-011147](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L356), [TC-011148](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L357), [TC-011149](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L358), [TC-011150](#tc-011150), [TC-011151](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L360), [TC-011152](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L361), [TC-011153](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L362), [TC-011154](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L363), [TC-011321](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L530), [TC-011322](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L531), [TC-011323](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L532), [TC-011324](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L533), [TC-011325](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L534), [TC-011326](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L535), [TC-011327](#tc-011327), [TC-011328](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L537), [TC-011329](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L538), [TC-011330](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L539), [TC-011331](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L540), [TC-011332](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L541), [TC-011333](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L542), [TC-011334](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L543), [TC-011335](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L544), [TC-011336](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L545), [TC-011337](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L546), [TC-011338](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L547), [TC-011388](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L597), [TC-011389](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L598), [TC-011390](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L599), [TC-011391](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L600), [TC-011392](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L601), [TC-011393](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L602), [TC-011394](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L603), [TC-011395](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L604), [TC-011414](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L623), [TC-011415](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L624), [TC-011416](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L625), [TC-011417](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L626), [TC-011428](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L637), [TC-011429](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L638), [TC-011430](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L639), [TC-011431](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L640), [TC-011442](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L651), [TC-011443](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L652), [TC-011444](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L653), [TC-011445](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L654), [TC-011446](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L655), [TC-011447](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L656), [TC-011448](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L657), [TC-011449](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L658), [TC-011465](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L674), [TC-011466](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L675), [TC-011467](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L676), [TC-011468](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L677), [TC-011479](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L688), [TC-011480](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L689), [TC-011486](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L695), [TC-011487](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L696), [TC-011488](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L697), [TC-011489](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L698), [TC-011490](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L699), [TC-011491](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L700), [TC-011492](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L701), [TC-011493](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L702), [TC-011494](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L703), [TC-011495](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L704), [TC-011496](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L705), [TC-011497](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L706), [TC-011513](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L722), [TC-011514](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L723), [TC-011515](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L724), [TC-011516](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L725), [TC-011517](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L726), [TC-011518](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L727), [TC-011519](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L728), [TC-011520](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L729), [TC-011521](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L730), [TC-011522](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L731), [TC-011523](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L732), [TC-011524](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L733), [TC-011525](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L734), [TC-011526](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L735), [TC-011527](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L736), [TC-011528](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L737), [TC-011529](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L738), [TC-011530](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L739), [TC-011531](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L740), [TC-011532](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L741), [TC-011533](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L742), [TC-011534](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L743), [TC-011535](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L744), [TC-011536](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L745), [TC-011569](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L778), [TC-011570](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L779), [TC-011571](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L780), [TC-011572](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L781), [TC-011573](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L782), [TC-011574](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L783), [TC-011575](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L784), [TC-011576](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L785), [TC-011577](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L786), [TC-011578](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L787), [TC-011579](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L788), [TC-011580](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L789), [TC-011593](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L802), [TC-011594](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L803), [TC-011595](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L804), [TC-011596](#tc-011596), [TC-011597](#tc-011597), [TC-011599](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L808), [TC-011601](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L810), [TC-011602](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L811), [TC-011603](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L812), [TC-011605](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L813), [TC-011606](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L814), [TC-011607](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L815), [TC-011608](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L816), [TC-011609](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L817), [TC-011611](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L819), [TC-011612](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L820)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-010773](#tc-010773) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L15)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-010773.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010773.step1.purchase.json), [TD-TC-010773.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010773.step2.reversal.json) |
| [TC-011596](#tc-011596) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L805)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only Variable Information Indicator value not in its documented valid values → declined | Variable Information Indicator value not in its documented valid values | [TD-TC-011596.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011596.json) |
| [TC-011597](#tc-011597) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L806)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry Variable Information Indicator one byte over its documented maximum length (3) → declined | Variable Information Indicator one byte over its documented maximum length (3) | [TD-TC-011597.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011597.json) |
| [TC-011127](#tc-011127) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L336)) | `requires_review` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-011127.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step1.auth-only.json), [TD-TC-011127.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step2.completion.json), [TD-TC-011127.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step3.totals.json) |
| [TC-011150](#tc-011150) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L359)) | `requires_review` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-011150.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step1.auth-only.json), [TD-TC-011150.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step2.completion.json), [TD-TC-011150.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step3.totals.json) |
| [TC-010759](#tc-010759) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L1)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-010759.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010759.json) |
| [TC-010791](#tc-010791) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L33)) | `requires_review` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-010791.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010791.step1.purchase.json), [TD-TC-010791.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010791.step2.totals.json) |
| [TC-010780](#tc-010780) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L22)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved | Valid flow: Purchase/Capture -> Purchase Reversal | [TD-TC-010780.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010780.step1.purchase.json), [TD-TC-010780.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010780.step2.reversal.json) |
| [TC-010792](#tc-010792) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L34)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture on a POS terminal with online pin → approved | Interaction (pairwise): Purchase/Capture on a POS terminal with online pin | [TD-TC-010792.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010792.json) |
| [TC-010799](#tc-010799) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L41)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Name Verification Service (NVS) Information, response table checked → approved | Response / oracle check: Purchase/Capture sending Table 034 Name Verification Service (NVS) Information -> response table checked | [TD-TC-010799.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010799.json) |
| [TC-011327](#tc-011327) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L536)) | `requires_review` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-011327.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011327.step1.return.json), [TD-TC-011327.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011327.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-010773 | - | [TD-TC-010773.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010773.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-010773 | - | [TD-TC-010773.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010773.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=102485AF67B3A021, 9F36=4D20, 9F37=3B0168E6, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-011596 | - | [TD-TC-011596.json line 56](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011596.json#L56) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-011596 | - | [TD-TC-011596.json line 59](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011596.json#L59) → `EMV Request Data Segment → EMVChipData` | `9F26=91ECB476F98F03E6, 9F36=3137, 9F37=51133C9D, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-011597 | - | [TD-TC-011597.json line 56](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011597.json#L56) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-011597 | - | [TD-TC-011597.json line 59](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011597.json#L59) → `EMV Request Data Segment → EMVChipData` | `9F26=E55210B091FED32B, 9F36=7160, 9F37=C737A70C, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-011127 | - | [TD-TC-011127.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-011127 | - | [TD-TC-011127.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=312E0C77DDAE16F1, 9F36=037C, 9F37=9C3218AA, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-011150 | - | [TD-TC-011150.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-011150 | - | [TD-TC-011150.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=AD21A0F6B122DF32, 9F36=694B, 9F37=530E28F2, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-011150 | - | [TD-TC-011150.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | `22 tags, CVM 9F34 = 5E0302` | Contactless chip data reuses the contact tag set |
| TC-010759 | - | [TD-TC-010759.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010759.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-010759 | - | [TD-TC-010759.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010759.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=F7B429167C947948, 9F36=A22E, 9F37=5DEFFCA0, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-010791 | - | [TD-TC-010791.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010791.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-010791 | - | [TD-TC-010791.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010791.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=80EB8E46180A506C, 9F36=1FA9, 9F37=53F9E041, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-010780 | - | [TD-TC-010780.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010780.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-010780 | - | [TD-TC-010780.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010780.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=89922785E74AA8BC, 9F36=145F, 9F37=3EBFB86B, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-010792 | - | [TD-TC-010792.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010792.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-010792 | - | [TD-TC-010792.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010792.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=5EB93B524842CB6C, 9F36=8054, 9F37=D18AE3F9, 95=8000048000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-010799 | - | [TD-TC-010799.json line 56](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010799.json#L56) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-010799 | - | [TD-TC-010799.json line 59](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010799.json#L59) → `EMV Request Data Segment → EMVChipData` | `9F26=CC8ADFA0E2A0E0CD, 9F36=E1FD, 9F37=8C137495, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |
| TC-011327 | - | [TD-TC-011327.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011327.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | `2012091700000100000102171` | The CA Public Key File Checksum is a sample value |
| TC-011327 | - | [TD-TC-011327.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011327.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | `9F26=4D281231640E48F6, 9F36=8E35, 9F37=772472C6, 95=8000008000` | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders |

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

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 3 shown (94 in the run) · **Defect id:** S-01 (also in 27-11 (95 test cases))

<details><summary>All 94 test cases of the run with this defect (click to expand)</summary>

[TC-011002](#tc-011002), [TC-011004](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L222), [TC-011005](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L223), [TC-011006](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L224), [TC-011007](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L225), [TC-011009](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L226), [TC-011010](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L227), [TC-011011](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L228), [TC-011012](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L229), [TC-011015](#tc-011015), [TC-011016](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L231), [TC-011017](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L232), [TC-011018](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L233), [TC-011019](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L234), [TC-011020](#tc-011020), [TC-011021](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L236), [TC-011022](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L237), [TC-011023](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L238), [TC-011024](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L239), [TC-011025](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L240), [TC-011026](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L241), [TC-011027](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L242), [TC-011028](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L243), [TC-011029](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L244), [TC-011030](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L245), [TC-011031](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L246), [TC-011032](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L247), [TC-011033](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L248), [TC-011034](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L249), [TC-011035](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L250), [TC-011036](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L251), [TC-011037](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L252), [TC-011039](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L253), [TC-011040](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L254), [TC-011041](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L255), [TC-011095](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L304), [TC-011096](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L305), [TC-011097](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L306), [TC-011098](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L307), [TC-011099](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L308), [TC-011100](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L309), [TC-011101](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L310), [TC-011102](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L311), [TC-011103](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L312), [TC-011104](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L313), [TC-011105](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L314), [TC-011106](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L315), [TC-011107](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L316), [TC-011108](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L317), [TC-011237](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L446), [TC-011238](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L447), [TC-011239](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L448), [TC-011240](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L449), [TC-011241](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L450), [TC-011242](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L451), [TC-011243](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L452), [TC-011244](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L453), [TC-011245](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L454), [TC-011246](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L455), [TC-011247](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L456), [TC-011248](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L457), [TC-011249](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L458), [TC-011250](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L459), [TC-011251](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L460), [TC-011252](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L461), [TC-011253](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L462), [TC-011254](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L463), [TC-011255](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L464), [TC-011256](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L465), [TC-011307](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L516), [TC-011308](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L517), [TC-011309](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L518), [TC-011310](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L519), [TC-011311](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L520), [TC-011312](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L521), [TC-011313](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L522), [TC-011314](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L523), [TC-011315](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L524), [TC-011316](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L525), [TC-011317](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L526), [TC-011318](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L527), [TC-011319](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L528), [TC-011320](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L529), [TC-011372](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L581), [TC-011373](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L582), [TC-011374](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L583), [TC-011375](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L584), [TC-011376](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L585), [TC-011377](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L586), [TC-011378](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L587), [TC-011379](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L588), [TC-011408](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L617), [TC-011409](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L618), [TC-011410](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L619)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-011015](#tc-011015) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L230)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined | [TD-TC-011015.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011015.step1.purchase.json), [TD-TC-011015.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011015.step2.reversal.json) |
| [TC-011002](#tc-011002) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L221)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-011002.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011002.json) |
| [TC-011020](#tc-011020) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L235)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture with cvv2 = true → approved | Decision table: Purchase/Capture with cvv2 = true | [TD-TC-011020.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011020.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-011015 | - | Card Discretionary Block Data (entry mode 10 steps) | `1029` | Expiry format for stored credentials is not stated |
| TC-011002 | - | Card Discretionary Block Data (entry mode 10 steps) | `0527` | Expiry format for stored credentials is not stated |
| TC-011020 | - | Card Discretionary Block Data (entry mode 10 steps) | `0527` | Expiry format for stored credentials is not stated |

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

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 2 shown (76 in the run) · **Defect id:** S-05 (also in 27-11 (76 test cases))

<details><summary>All 76 test cases of the run with this defect (click to expand)</summary>

[TC-010782](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L24), [TC-010783](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L25), [TC-010826](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L68), [TC-010827](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L69), [TC-010868](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L105), [TC-010869](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L106), [TC-010907](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L139), [TC-010908](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L140), [TC-010946](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L172), [TC-010947](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L173), [TC-010985](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L205), [TC-010986](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L206), [TC-011026](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L241), [TC-011027](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L242), [TC-011064](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L273), [TC-011065](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L274), [TC-011112](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L321), [TC-011113](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L322), [TC-011115](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L324), [TC-011116](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L325), [TC-011117](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L326), [TC-011118](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L327), [TC-011119](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L328), [TC-011120](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L329), [TC-011121](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L330), [TC-011122](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L331), [TC-011123](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L332), [TC-011127](#tc-011127), [TC-011130](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L339), [TC-011135](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L344), [TC-011136](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L345), [TC-011138](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L347), [TC-011139](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L348), [TC-011140](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L349), [TC-011141](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L350), [TC-011142](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L351), [TC-011143](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L352), [TC-011144](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L353), [TC-011145](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L354), [TC-011146](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L355), [TC-011150](#tc-011150), [TC-011153](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L362), [TC-011168](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L377), [TC-011169](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L378), [TC-011188](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L397), [TC-011189](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L398), [TC-011208](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L417), [TC-011209](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L418), [TC-011228](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L437), [TC-011229](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L438), [TC-011248](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L457), [TC-011249](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L458), [TC-011268](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L477), [TC-011269](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L478), [TC-011515](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L724), [TC-011516](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L725), [TC-011517](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L726), [TC-011518](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L727), [TC-011519](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L728), [TC-011520](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L729), [TC-011521](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L730), [TC-011522](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L731), [TC-011527](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L736), [TC-011528](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L737), [TC-011529](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L738), [TC-011530](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L739), [TC-011531](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L740), [TC-011532](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L741), [TC-011533](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L742), [TC-011534](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L743), [TC-011545](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L754), [TC-011546](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L755), [TC-011555](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L764), [TC-011556](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L765), [TC-011565](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L774), [TC-011566](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L775)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-011127](#tc-011127) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L336)) | `requires_review` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-011127.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step1.auth-only.json), [TD-TC-011127.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step2.completion.json), [TD-TC-011127.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step3.totals.json) |
| [TC-011150](#tc-011150) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L359)) | `requires_review` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-011150.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step1.auth-only.json), [TD-TC-011150.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step2.completion.json), [TD-TC-011150.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-011127 | 2 | TD-TC-011127.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |
| TC-011150 | 2 | TD-TC-011150.step2.completion.json | `(absent)` | The completion of an EMV authorization carries no chip data |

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

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 4 shown (74 in the run) · **Defect id:** I-05 (also in 27-11 (74 test cases))

<details><summary>All 74 test cases of the run with this defect (click to expand)</summary>

[TC-010790](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L32), [TC-010791](#tc-010791), [TC-010834](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L76), [TC-010835](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L77), [TC-010876](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L113), [TC-010877](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L114), [TC-010915](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L147), [TC-010916](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L148), [TC-010954](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L180), [TC-010955](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L181), [TC-010993](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L213), [TC-010994](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L214), [TC-011034](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L249), [TC-011035](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L250), [TC-011072](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L281), [TC-011073](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L282), [TC-011092](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L301), [TC-011093](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L302), [TC-011106](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L315), [TC-011107](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L316), [TC-011126](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L335), [TC-011127](#tc-011127), [TC-011128](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L337), [TC-011149](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L358), [TC-011150](#tc-011150), [TC-011151](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L360), [TC-011172](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L381), [TC-011173](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L382), [TC-011174](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L383), [TC-011192](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L401), [TC-011193](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L402), [TC-011194](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L403), [TC-011212](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L421), [TC-011213](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L422), [TC-011214](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L423), [TC-011232](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L441), [TC-011233](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L442), [TC-011234](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L443), [TC-011252](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L461), [TC-011253](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L462), [TC-011254](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L463), [TC-011272](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L481), [TC-011273](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L482), [TC-011274](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L483), [TC-011286](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L495), [TC-011287](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L496), [TC-011288](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L497), [TC-011316](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L525), [TC-011317](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L526), [TC-011318](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L527), [TC-011326](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L535), [TC-011327](#tc-011327), [TC-011335](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L544), [TC-011336](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L545), [TC-011344](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L553), [TC-011345](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L554), [TC-011353](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L562), [TC-011354](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L563), [TC-011361](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L570), [TC-011362](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L571), [TC-011369](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L578), [TC-011370](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L579), [TC-011377](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L586), [TC-011378](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L587), [TC-011385](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L594), [TC-011386](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L595), [TC-011389](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L598), [TC-011393](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L602), [TC-011397](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L606), [TC-011400](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L609), [TC-011403](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L612), [TC-011406](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L615), [TC-011409](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L618), [TC-011412](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L621)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-011127](#tc-011127) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L336)) | `requires_review` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-011127.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step1.auth-only.json), [TD-TC-011127.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step2.completion.json), [TD-TC-011127.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step3.totals.json) |
| [TC-011150](#tc-011150) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L359)) | `requires_review` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-011150.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step1.auth-only.json), [TD-TC-011150.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step2.completion.json), [TD-TC-011150.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step3.totals.json) |
| [TC-010791](#tc-010791) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L33)) | `requires_review` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Purchase/Capture approved -> Totals Request | [TD-TC-010791.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010791.step1.purchase.json), [TD-TC-010791.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010791.step2.totals.json) |
| [TC-011327](#tc-011327) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L536)) | `requires_review` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-011327.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011327.step1.return.json), [TD-TC-011327.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011327.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-011127 | 3 | [TD-TC-011127.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step3.totals.json#L5) → `Totals Data Segment` | `GMRU94LB, 5ACRRUMP, JE68TQDM` | The device version fields of the Totals Request are generated values |
| TC-011150 | 3 | [TD-TC-011150.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step3.totals.json#L5) → `Totals Data Segment` | `VJ31FODB, D9J3I7SV, HCBO4UQN` | The device version fields of the Totals Request are generated values |
| TC-010791 | 2 | [TD-TC-010791.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010791.step2.totals.json#L5) → `Totals Data Segment` | `7O2JSO4M, QL06IND2, N0J7MMC6` | The device version fields of the Totals Request are generated values |
| TC-011327 | 2 | [TD-TC-011327.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011327.step2.totals.json#L5) → `Totals Data Segment` | `3KO5AAV2, WQMH6BX7, UBTAB99M` | The device version fields of the Totals Request are generated values |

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

**Test data excerpt - [TC-011127](#tc-011127), step 3, `TD-TC-011127.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d12"></a>

## Defect 12: Totals: Authorization Only (AO) bucket after the flow

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 2 shown (10 in the run) · **Defect id:** S-02 (also in 27-11 (10 test cases))

<details><summary>All 10 test cases of the run with this defect (click to expand)</summary>

[TC-011127](#tc-011127), [TC-011150](#tc-011150), [TC-011173](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L382), [TC-011193](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L402), [TC-011213](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L422), [TC-011233](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L442), [TC-011253](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L462), [TC-011273](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L482), [TC-011287](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L496), [TC-011317](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L526)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-011127](#tc-011127) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L336)) | `requires_review` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-011127.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step1.auth-only.json), [TD-TC-011127.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step2.completion.json), [TD-TC-011127.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step3.totals.json) |
| [TC-011150](#tc-011150) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L359)) | `requires_review` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | Running total / state: Authorization Only -> Purchase/Capture -> Totals Request | [TD-TC-011150.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step1.auth-only.json), [TD-TC-011150.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step2.completion.json), [TD-TC-011150.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step3.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-011127 | 3 | [TD-TC-011127.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step3.totals.json#L5) → `Totals Data Segment` | `DS  ` | The Authorization Only step has no AO bucket in the totals |
| TC-011150 | 3 | [TD-TC-011150.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step3.totals.json#L5) → `Totals Data Segment` | `DS  ` | The Authorization Only step has no AO bucket in the totals |

### Expected behavior

- Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.

### Why it matters

- Section 12.6 lists Preauthorization (AO) as bucket 4, and the grand total leaves the AO bucket out. This flow has an approved Authorization Only, but only the DS bucket is sent. ATL105 says cancellations subtract from the AO bucket; it does not say whether a completed authorization stays in it.

### Acceptance criteria

- Confirm with BUYPASS.

**Specification reference (ATL105, word for word):**

- Section 12.6 Totals Data Segment, PDF p.237 (printed 12-20): "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." ([ATL105 text line 13692](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L13692))
- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" ([ATL105 text line 3719](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3719))

**Test data excerpt - [TC-011127](#tc-011127), step 3, `TD-TC-011127.step3.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; D-01: Count 00001, amount 00001500, grand total 00001500; S-02: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
```

<a id="d13"></a>

## Defect 13: Expected Response Code not stated for a step, or several codes accepted

**Priority:** Medium · **Kind:** Test case issue to correct · **Test cases:** 2 shown (294 in the run) · **Defect id:** C-04 (also in 27-11 (299 test cases))

<details><summary>All 294 test cases of the run with this defect (click to expand)</summary>

[TC-010780](#tc-010780), [TC-010781](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L23), [TC-010782](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L24), [TC-010784](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L26), [TC-010786](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L28), [TC-010787](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L29), [TC-010788](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L30), [TC-010789](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L31), [TC-010790](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L32), [TC-010824](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L66), [TC-010825](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L67), [TC-010826](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L68), [TC-010828](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L70), [TC-010830](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L72), [TC-010831](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L73), [TC-010832](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L74), [TC-010833](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L75), [TC-010834](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L76), [TC-010844](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L86), [TC-010866](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L103), [TC-010867](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L104), [TC-010868](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L105), [TC-010870](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L107), [TC-010872](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L109), [TC-010873](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L110), [TC-010874](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L111), [TC-010875](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L112), [TC-010876](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L113), [TC-010884](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L121), [TC-010905](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L137), [TC-010906](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L138), [TC-010907](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L139), [TC-010909](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L141), [TC-010911](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L143), [TC-010912](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L144), [TC-010913](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L145), [TC-010914](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L146), [TC-010915](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L147), [TC-010944](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L170), [TC-010945](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L171), [TC-010946](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L172), [TC-010948](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L174), [TC-010950](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L176), [TC-010951](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L177), [TC-010952](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L178), [TC-010953](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L179), [TC-010954](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L180), [TC-010983](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L203), [TC-010984](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L204), [TC-010985](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L205), [TC-010987](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L207), [TC-010989](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L209), [TC-010990](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L210), [TC-010991](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L211), [TC-010992](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L212), [TC-010993](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L213), [TC-011024](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L239), [TC-011025](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L240), [TC-011026](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L241), [TC-011028](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L243), [TC-011030](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L245), [TC-011031](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L246), [TC-011032](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L247), [TC-011033](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L248), [TC-011034](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L249), [TC-011062](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L271), [TC-011063](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L272), [TC-011064](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L273), [TC-011066](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L275), [TC-011068](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L277), [TC-011069](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L278), [TC-011070](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L279), [TC-011071](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L280), [TC-011072](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L281), [TC-011080](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L289), [TC-011087](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L296), [TC-011088](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L297), [TC-011089](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L298), [TC-011090](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L299), [TC-011091](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L300), [TC-011092](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L301), [TC-011101](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L310), [TC-011102](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L311), [TC-011103](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L312), [TC-011104](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L313), [TC-011105](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L314), [TC-011106](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L315), [TC-011114](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L323), [TC-011116](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L325), [TC-011117](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L326), [TC-011120](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L329), [TC-011124](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L333), [TC-011125](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L334), [TC-011126](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L335), [TC-011137](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L346), [TC-011139](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L348), [TC-011140](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L349), [TC-011143](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L352), [TC-011147](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L356), [TC-011148](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L357), [TC-011149](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L358), [TC-011155](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L364), [TC-011162](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L371), [TC-011164](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L373), [TC-011165](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L374), [TC-011168](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L377), [TC-011170](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L379), [TC-011171](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L380), [TC-011172](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L381), [TC-011182](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L391), [TC-011184](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L393), [TC-011185](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L394), [TC-011188](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L397), [TC-011190](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L399), [TC-011191](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L400), [TC-011192](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L401), [TC-011202](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L411), [TC-011204](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L413), [TC-011205](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L414), [TC-011208](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L417), [TC-011210](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L419), [TC-011211](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L420), [TC-011212](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L421), [TC-011222](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L431), [TC-011224](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L433), [TC-011225](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L434), [TC-011228](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L437), [TC-011230](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L439), [TC-011231](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L440), [TC-011232](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L441), [TC-011242](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L451), [TC-011244](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L453), [TC-011245](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L454), [TC-011248](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L457), [TC-011250](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L459), [TC-011251](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L460), [TC-011252](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L461), [TC-011262](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L471), [TC-011264](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L473), [TC-011265](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L474), [TC-011268](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L477), [TC-011270](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L479), [TC-011271](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L480), [TC-011272](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L481), [TC-011282](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L491), [TC-011284](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L493), [TC-011285](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L494), [TC-011286](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L495), [TC-011291](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L500), [TC-011292](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L501), [TC-011293](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L502), [TC-011294](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L503), [TC-011295](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L504), [TC-011296](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L505), [TC-011297](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L506), [TC-011298](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L507), [TC-011299](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L508), [TC-011300](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L509), [TC-011312](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L521), [TC-011314](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L523), [TC-011315](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L524), [TC-011316](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L525), [TC-011321](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L530), [TC-011322](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L531), [TC-011323](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L532), [TC-011324](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L533), [TC-011325](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L534), [TC-011326](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L535), [TC-011327](#tc-011327), [TC-011328](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L537), [TC-011330](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L539), [TC-011331](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L540), [TC-011332](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L541), [TC-011333](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L542), [TC-011334](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L543), [TC-011335](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L544), [TC-011336](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L545), [TC-011337](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L546), [TC-011339](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L548), [TC-011340](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L549), [TC-011341](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L550), [TC-011342](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L551), [TC-011343](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L552), [TC-011344](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L553), [TC-011345](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L554), [TC-011347](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L556), [TC-011348](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L557), [TC-011349](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L558), [TC-011350](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L559), [TC-011351](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L560), [TC-011352](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L561), [TC-011353](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L562), [TC-011354](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L563), [TC-011356](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L565), [TC-011357](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L566), [TC-011358](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L567), [TC-011359](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L568), [TC-011360](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L569), [TC-011361](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L570), [TC-011362](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L571), [TC-011364](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L573), [TC-011365](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L574), [TC-011366](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L575), [TC-011367](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L576), [TC-011368](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L577), [TC-011369](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L578), [TC-011370](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L579), [TC-011372](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L581), [TC-011373](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L582), [TC-011374](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L583), [TC-011375](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L584), [TC-011376](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L585), [TC-011377](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L586), [TC-011378](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L587), [TC-011380](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L589), [TC-011381](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L590), [TC-011382](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L591), [TC-011383](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L592), [TC-011384](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L593), [TC-011385](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L594), [TC-011386](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L595), [TC-011388](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L597), [TC-011389](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L598), [TC-011390](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L599), [TC-011392](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L601), [TC-011393](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L602), [TC-011394](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L603), [TC-011396](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L605), [TC-011397](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L606), [TC-011399](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L608), [TC-011400](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L609), [TC-011402](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L611), [TC-011403](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L612), [TC-011405](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L614), [TC-011406](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L615), [TC-011408](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L617), [TC-011409](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L618), [TC-011411](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L620), [TC-011412](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L621), [TC-011443](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L652), [TC-011447](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L656), [TC-011451](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L660), [TC-011454](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L663), [TC-011457](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L666), [TC-011460](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L669), [TC-011463](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L672), [TC-011479](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L688), [TC-011480](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L689), [TC-011481](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L690), [TC-011482](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L691) and 44 more - every one is in [Defects_in_the_run.csv](Defects_in_the_run.csv)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-010780](#tc-010780) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L22)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved | Valid flow: Purchase/Capture -> Purchase Reversal | [TD-TC-010780.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010780.step1.purchase.json), [TD-TC-010780.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010780.step2.reversal.json) |
| [TC-011327](#tc-011327) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L536)) | `requires_review` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-011327.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011327.step1.return.json), [TD-TC-011327.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011327.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-010780 | - | test case record [test_cases.jsonl line 22](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L22) → `expected_response.response_code (step 2)` | `expected_response.response_code (step 2)` = `null` | The test case accepts several Response Codes instead of one |
| TC-011327 | - | test case record [test_cases.jsonl line 536](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L536) → `step 1 expected_response` | `step 1 expected_response` = `null` | The test case does not state the expected Response Code |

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

## Defect 14: Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 1 shown (104 in the run) · **Defect id:** I-12 (also in 27-11 (102 test cases))

<details><summary>All 104 test cases of the run with this defect (click to expand)</summary>

[TC-010792](#tc-010792), [TC-010798](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L40), [TC-010822](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L64), [TC-010840](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L82), [TC-010878](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L115), [TC-010881](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L118), [TC-010917](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L149), [TC-010920](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L152), [TC-010956](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L182), [TC-010959](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L185), [TC-010995](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L215), [TC-010998](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L218), [TC-011039](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L253), [TC-011074](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L283), [TC-011077](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L286), [TC-011094](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L303), [TC-011108](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L317), [TC-011130](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L339), [TC-011131](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L340), [TC-011153](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L362), [TC-011154](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L363), [TC-011175](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L384), [TC-011176](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L385), [TC-011195](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L404), [TC-011196](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L405), [TC-011215](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L424), [TC-011216](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L425), [TC-011235](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L444), [TC-011236](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L445), [TC-011255](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L464), [TC-011256](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L465), [TC-011275](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L484), [TC-011276](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L485), [TC-011289](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L498), [TC-011290](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L499), [TC-011291](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L500), [TC-011292](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L501), [TC-011293](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L502), [TC-011294](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L503), [TC-011295](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L504), [TC-011296](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L505), [TC-011297](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L506), [TC-011298](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L507), [TC-011299](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L508), [TC-011300](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L509), [TC-011319](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L528), [TC-011320](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L529), [TC-011329](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L538), [TC-011338](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L547), [TC-011346](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L555), [TC-011355](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L564), [TC-011363](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L572), [TC-011371](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L580), [TC-011379](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L588), [TC-011387](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L596), [TC-011391](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L600), [TC-011395](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L604), [TC-011398](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L607), [TC-011401](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L610), [TC-011404](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L613), [TC-011407](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L616), [TC-011410](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L619), [TC-011413](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L622), [TC-011415](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L624), [TC-011417](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L626), [TC-011419](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L628), [TC-011421](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L630), [TC-011423](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L632), [TC-011425](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L634), [TC-011427](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L636), [TC-011429](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L638), [TC-011431](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L640), [TC-011433](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L642), [TC-011435](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L644), [TC-011437](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L646), [TC-011439](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L648), [TC-011441](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L650), [TC-011445](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L654), [TC-011449](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L658), [TC-011452](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L661), [TC-011455](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L664), [TC-011458](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L667), [TC-011461](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L670), [TC-011464](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L673), [TC-011466](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L675), [TC-011468](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L677), [TC-011470](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L679), [TC-011472](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L681), [TC-011474](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L683), [TC-011476](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L685), [TC-011478](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L687), [TC-011491](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L700), [TC-011497](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L706), [TC-011502](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L711), [TC-011507](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L716), [TC-011512](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L721), [TC-011524](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L733), [TC-011536](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L745), [TC-011548](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L757), [TC-011558](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L767), [TC-011568](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L777), [TC-011606](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L814), [TC-011607](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L815), [TC-011608](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L816)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-010792](#tc-010792) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L34)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture on a POS terminal with online pin → approved | Interaction (pairwise): Purchase/Capture on a POS terminal with online pin | [TD-TC-010792.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010792.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-010792 | 1 | [TD-TC-010792.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010792.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | `7B8798D87DCBE546BD6AE8B759EB6D83A095` | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data |

### Expected behavior

- Client to supply the value; recalculate the segment length when it is filled in.

### Why it matters

- Declared stand-in: test_data_meta/TD-TC-010792.meta.json lists EncryptedPINBlockData = '7B8798D87DCBE546BD6AE8B759EB6D83A095' as awaiting_client_value (replaced by DUKPT KSN + PIN block from the client's online-PIN test card and key (p.382)). The validator reported D-06 X_TD_DIFFERS_FROM_TC: Encrypted PIN Block Data is sent although the test case omits it - The test case leaves Encrypted PIN Block Data out (method awaiting_client_value), but the file sends '7B8798D87DCBE546BD6AE8B759EB6D83A095'.

### Acceptance criteria

- Client to supply the value; recalculate the segment length when it is filled in.

**Test data excerpt - [TC-010792](#tc-010792), step 1, `TD-TC-010792.json` (selected fields, actual then expected):**

```jsonc
// actual - line 16
"EncryptedPINBlockData": "7B8798D87DCBE546BD6AE8B759EB6D83A095",
// expected
"EncryptedPINBlockData": "7B8798D87DCBE546BD6AE8B759EB6D83A095",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
```

<a id="d15"></a>

## Defect 15: Claimed table not in the test data yet - the test case lists it as client data to supply

**Priority:** Medium · **Kind:** Awaiting client input / run-time value · **Test cases:** 1 shown (8 in the run) · **Defect id:** I-10 (new in this run (0 test cases in 27-11))

<details><summary>All 8 test cases of the run with this defect (click to expand)</summary>

[TC-010799](#tc-010799), [TC-010841](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L83), [TC-010882](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L119), [TC-010921](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L153), [TC-010960](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L186), [TC-010999](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L219), [TC-011040](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L254), [TC-011078](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L287)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-010799](#tc-010799) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L41)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Name Verification Service (NVS) Information, response table checked → approved | Response / oracle check: Purchase/Capture sending Table 034 Name Verification Service (NVS) Information -> response table checked | [TD-TC-010799.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010799.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-010799 | 1 | [TD-TC-010799.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010799.json#L27) → `Variable Information Data Segment` | `Segment 111 tables sent: 005, 030, 031, 034; expected back: Segment 112 Table 003 AVS or NVS or Both Information` | AVS data (Table 003) is not in the test data yet - the test case waits for client data |

### Expected behavior

- Send Table 003 in Segment 111 with the cardholder's ZIP Code (5 characters + 4 spaces, or ZIP+4) and street address (up to 20 characters) from the client's test card data, recalculate the Segment 111 length and assert the AVS result in Segment 112 Table 003 - or drop the AVS expectation. AVS is used primarily for non-face-to-face transactions (mail/phone order, CAT), so confirm the card-present variants with BUYPASS.

### Why it matters

- tx_legs[0].response_tables expects Segment 112 Table 003 AVS or NVS or Both Information; the request does not send AVS data (Table 003) yet and the test case lists it as client data ("Table 034 Name Verification Service (NVS) Information data from the merchant's configuration (the layout gives no single spec value) - p.579 AVS-mismatch test card/address. Terminal Identifier of merc").

### Acceptance criteria

- Client to supply the table data; then add the table to Segment 111 and recalculate its length.

**Specification reference (ATL105, word for word):**

- Element 116 Additional Information Indicator (Chapter 13), PDF p.433 (printed 13-93): "A Financial Transaction Request initiates transmittal of AVS information (003) and CVV information (004) in a Financial Transaction Response." ([ATL105 text line 24543](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L24543))
- Section 10.1.3 Address Verification Service, PDF p.86 (printed 10-7): "The device sends a transaction request to BUYPASS containing the AVS information in the Variable Information Data Segment" ([ATL105 text line 4205](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4205))
- Section 10.1.3 Address Verification Service, PDF p.86 (printed 10-7): "The authorizer returns a response containing both the transaction authorization Response Code and the AVS information in the Additional Information Data Segment" ([ATL105 text line 4208](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4208))
- Section 10.1.3 Address Verification Service, PDF p.86 (printed 10-7): "Address Verification Service (AVS) is a credit card authorization tool used for transactions performed primarily in a non-face-to-face environment, such as mail order, phone order, or customer-activated terminal (CAT)." ([ATL105 text line 4201](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L4201))
- Element 113 Variable Information (Chapter 13), PDF p.426 (printed 13-86): "When Element No. 111 (Variable Information Indicator) has a value of 003 (AVS indicator), address information (street name, ZIP Code™/ZIP+4®) is included here." ([ATL105 text line 24187](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L24187))
- Appendix I. Variable Information Data Layouts - AVS Information (Table 003), PDF p.554 (printed Appendix I-5): "ZIP Code™ (5 characters), followed by 4 spaces, for a total of 9 characters; or" ([ATL105 text line 29761](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29761))
- Appendix I. Variable Information Data Layouts - AVS Information (Table 003), PDF p.554 (printed Appendix I-5): "The remaining 00–20 characters contain street address information." ([ATL105 text line 29764](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L29764))
- Appendix K. Additional Information Data Layouts - AVS or NVS or Both Information (Table 003), PDF p.643 (printed Appendix K-4): "Identifies the AVS or NVS or both response from the authorizer." ([ATL105 text line 34943](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L34943))
- Element 111 Variable Information Indicator (Chapter 13), PDF p.423 (printed 13-83): "003 Address verification service (AVS) indicator" ([ATL105 text line 24054](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L24054))

**Test data excerpt - [TC-010799](#tc-010799), step 1, `TD-TC-010799.json` (selected fields, actual then expected):**

```jsonc
// actual - line 29
"SegmentLength": "118",
// expected
"SegmentLength": "118",  // I-10: recalculate: 118 + 6 + length of the Table 003 data
// actual - not in the request
// expected
{  // I-10: Table 003 AVS Information - the request initiates the AVS result the test expects back
  "VariableInformationIndicator": "003",
  "VariableInformationLength": "<length of the AVS data, up to 029>",
  "VariableInformation": "<ZIP Code + 4 spaces, or ZIP+4><street address, up to 20 characters>"  // the cardholder's billing address - client test card data (Appendix I)
}
```

<a id="d16"></a>

## Defect 16: Same request as another test case (difference only on the device / response side)

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (1 in the run) · **Defect id:** C-08 (new in this run (0 test cases in 27-11))

<details><summary>All 1 test cases of the run with this defect (click to expand)</summary>

[TC-011020](#tc-011020)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-011020](#tc-011020) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L235)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture with cvv2 = true → approved | Decision table: Purchase/Capture with cvv2 = true | [TD-TC-011020.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011020.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-011020 | 1 | TD-TC-011020.json vs TD-TC-011019.json | `expected 0 vs 0` | Same request as TC-011019 (BR5_TS7_TC14) |

### Expected behavior

- Check the difference on the device / in the response; optionally use another card.

### Why it matters

- Apart from the Sequence Number the message is identical to TC-011019 (all segments compared). TC-011019 expects 0; this test expects 0. What makes the two tests different is not in the message sent to BUYPASS.

### Acceptance criteria

- Check the difference on the device or in the response; optionally use another card.

<a id="d17"></a>

## Defect 17: Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts

**Priority:** Medium · **Kind:** To confirm with BUYPASS / SME · **Test cases:** 1 shown (8 in the run) · **Defect id:** S-06 (also in 27-11 (8 test cases))

<details><summary>All 8 test cases of the run with this defect (click to expand)</summary>

[TC-011327](#tc-011327), [TC-011336](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L545), [TC-011345](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L554), [TC-011354](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L563), [TC-011362](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L571), [TC-011370](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L579), [TC-011378](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L587), [TC-011386](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L595)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-011327](#tc-011327) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L536)) | `requires_review` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | Running total / state: Merchandise Return approved -> Totals Request | [TD-TC-011327.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011327.step1.return.json), [TD-TC-011327.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011327.step2.totals.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-011327 | 2 | [TD-TC-011327.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011327.step2.totals.json#L5) → `Totals Data Segment` | `count 00001, amount 00000000, grand total 00000000` | The totals do not match the transactions of the flow |

### Expected behavior

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

### Why it matters

- Section 9.2: a Merchandise Return increases the count and decreases the dollar amount, so the card bucket nets to count 00001 and amount -$15.00. Card Type Total Amount (Element 15) is a fixed-length unsigned 8-digit amount and ATL105 does not say how a negative net amount is sent; the file sends 00000000.

### Acceptance criteria

- Confirm with BUYPASS how a negative net amount is reported in the Totals Request.

**Specification reference (ATL105, word for word):**

- Section 9.2 Local Totals, PDF p.72 (printed 9-8): "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." ([ATL105 text line 3733](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L3733))
- Element 15 Card Type Total Amount (Chapter 13), PDF p.374 (printed 13-34): "Fixed length of eight digits with two assumed decimal places" ([ATL105 text line 21868](../../specifications/ATL105/docs/specs/extracted_text_new.txt#L21868))

**Test data excerpt - [TC-011327](#tc-011327), step 2, `TD-TC-011327.step2.totals.json` (selected fields, actual then expected):**

```jsonc
// actual - line 5
"Totals Data Segment": {
// expected
"Totals Data Segment": {  // I-05: Use the versions of the certified device that runs the test.; S-06: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
```

<a id="d18"></a>

## Defect 18: ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context

**Priority:** Low · **Kind:** Citation issue · **Test cases:** 4 shown (100 in the run) · **Defect id:** Q-03 (also in 27-11 (95 test cases))

<details><summary>All 100 test cases of the run with this defect (click to expand)</summary>

[TC-010760](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L2), [TC-010766](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L8), [TC-010767](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L9), [TC-010782](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L24), [TC-010783](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L25), [TC-010787](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L29), [TC-010803](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L45), [TC-010809](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L51), [TC-010810](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L52), [TC-010826](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L68), [TC-010827](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L69), [TC-010831](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L73), [TC-010845](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L87), [TC-010852](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L92), [TC-010868](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L105), [TC-010869](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L106), [TC-010873](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L110), [TC-010885](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L122), [TC-010892](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L127), [TC-010907](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L139), [TC-010908](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L140), [TC-010912](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L144), [TC-010923](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L155), [TC-010930](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L160), [TC-010946](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L172), [TC-010947](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L173), [TC-010951](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L177), [TC-010963](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L188), [TC-010970](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L193), [TC-010985](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L205), [TC-010986](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L206), [TC-010990](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L210), [TC-011002](#tc-011002), [TC-011009](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L226), [TC-011019](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L234), [TC-011020](#tc-011020), [TC-011026](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L241), [TC-011027](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L242), [TC-011031](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L246), [TC-011042](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L256), [TC-011049](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L261), [TC-011064](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L273), [TC-011065](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L274), [TC-011069](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L278), [TC-011120](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L329), [TC-011121](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L330), [TC-011143](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L352), [TC-011144](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L353), [TC-011168](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L377), [TC-011169](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L378), [TC-011188](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L397), [TC-011189](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L398), [TC-011208](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L417), [TC-011209](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L418), [TC-011228](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L437), [TC-011229](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L438), [TC-011248](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L457), [TC-011249](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L458), [TC-011268](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L477), [TC-011269](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L478), [TC-011291](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L500), [TC-011292](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L501), [TC-011293](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L502), [TC-011294](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L503), [TC-011295](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L504), [TC-011296](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L505), [TC-011297](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L506), [TC-011298](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L507), [TC-011299](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L508), [TC-011300](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L509), [TC-011519](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L728), [TC-011520](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L729), [TC-011531](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L740), [TC-011532](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L741), [TC-011545](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L754), [TC-011546](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L755), [TC-011555](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L764), [TC-011556](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L765), [TC-011565](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L774), [TC-011566](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L775), [TC-011570](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L779), [TC-011576](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L785), [TC-011593](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L802), [TC-011594](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L803), [TC-011595](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L804), [TC-011596](#tc-011596), [TC-011597](#tc-011597), [TC-011599](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L808), [TC-011600](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L809), [TC-011601](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L810), [TC-011602](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L811), [TC-011603](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L812), [TC-011605](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L813), [TC-011606](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L814), [TC-011607](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L815), [TC-011608](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L816), [TC-011609](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L817), [TC-011610](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L818), [TC-011611](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L819), [TC-011612](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L820)

</details>

### TC and TD references

| Test case | Status | Test name (merchant prefix left out) | Recorded objective | Test data |
|---|---|---|---|---|
| [TC-011596](#tc-011596) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L805)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only Variable Information Indicator value not in its documented valid values → declined | Variable Information Indicator value not in its documented valid values | [TD-TC-011596.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011596.json) |
| [TC-011597](#tc-011597) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L806)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry Variable Information Indicator one byte over its documented maximum length (3) → declined | Variable Information Indicator one byte over its documented maximum length (3) | [TD-TC-011597.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011597.json) |
| [TC-011002](#tc-011002) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L221)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved | Happy path: Purchase/Capture approved | [TD-TC-011002.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011002.json) |
| [TC-011020](#tc-011020) ([definition](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L235)) | `needs_client_input` | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture with cvv2 = true → approved | Decision table: Purchase/Capture with cvv2 = true | [TD-TC-011020.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011020.json) |

### Actual evidence

| Test case | Step | Where | Actual | What it means |
|---|---|---|---|---|
| TC-011596 | - | test case record [test_cases.jsonl line 805](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L805) → `spec_basis[5]` | `spec_basis[5]` = `p.422: "Variable Information Indicator: AN max 3"` | The quote cited for p.422 is not word-for-word in ATL105 |
| TC-011597 | - | test case record [test_cases.jsonl line 806](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L806) → `spec_basis[5]` | `spec_basis[5]` = `p.422: "Variable Information Indicator: AN max 3"` | The quote cited for p.422 is not word-for-word in ATL105 |
| TC-011002 | - | test case record [test_cases.jsonl line 221](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L221) → `spec_basis[12]` | `spec_basis[12]` = `p.153: "stored credential POS Entry Mode value of '10'"` | The quote cited for p.153 is not word-for-word in ATL105 |
| TC-011020 | - | test case record [test_cases.jsonl line 235](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L235) → `spec_basis[2]` | `spec_basis[2]` = `p.572: "Length Sub-Table an1 Valid Values:"1" = FD uComm Gateway Data"` | The quote cited for p.572 is not word-for-word in ATL105 |
| TC-011020 | - | test case record [test_cases.jsonl line 235](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L235) → `spec_basis[4]` | `spec_basis[4]` = p.632: "0 = False 1 = True Sub Table ID "04" Local Tax Included Indicator Field Attributes Description Sub-Table an2 Fixed Value:" | The quote cited for p.632 is not word-for-word in ATL105 |
| TC-011020 | - | test case record [test_cases.jsonl line 235](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L235) → `spec_basis[5]` | `spec_basis[5]` = p.633: "Sub Table ID "10" Other Tax Included Indicator Field Attributes Description Sub-Table an2 Fixed Value:" | The quote cited for p.633 is not word-for-word in ATL105 |

### Expected behavior

- Quote the text exactly as it appears on the page.

### Why it matters

- The test case quotes "Variable Information Indicator: AN max 3" for p.422. Not word-for-word: all its words are on the cited page, but not in this form.
- The test case quotes "Length Sub-Table an1 Valid Values:"1" = FD uComm Gateway Data" for p.572. Not word-for-word: all its words are on the cited page, but not in this form.

**BA explanation:** "Some quotes the generator wrote into the test cases cite the wrong page, give no page, or are not ATL105 text. They do not change the request, but a reviewer following the citation will not find the rule."

### Acceptance criteria

- Every spec_basis quote is ATL105 text, word for word, on the cited page and about this transaction.

<a id="not-defects"></a>

## Not defects (shown so they are not raised again)

One row per kind of finding with its first example; each test case section below lists its own.

| Kind | Finding (first example) | Test cases | Actual | Where | Why it is correct |
|---|---|---|---|---|---|
| Information | Join Account Number and expiry with '=' in the wire message | [TC-010773](#tc-010773), [TC-011015](#tc-011015), [TC-011127](#tc-011127), [TC-011150](#tc-011150), [TC-011280](#tc-011280), [TC-010780](#tc-010780) | `6011821968912124 / 3103` | [TD-TC-010773.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010773.step2.reversal.json#L14), [TD-TC-010773.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010773.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 6011821968912124=3103. No change in the test data. |
| Intended violation of a negative test (correct) | Step 2: same sequence number as the original - check failed | [TC-010773](#tc-010773), [TC-011015](#tc-011015), [TC-011280](#tc-011280) | `000002` | [TD-TC-010773.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010773.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `107731`). |
| Intended violation of a negative test (correct) | Table 005 value is not valid | [TC-011596](#tc-011596), [TC-011597](#tc-011597) | `398` | [TD-TC-011596.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011596.json#L27) → `Variable Information Data Segment → VariableInformationSection[3]` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A valid code.`). |
| Intended violation of a negative test (correct) | Variable Information Indicator 'AAA' is not an ATL105 table ID | [TC-011596](#tc-011596), [TC-011597](#tc-011597) | `AAA` | [TD-TC-011596.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011596.json#L27) → `Variable Information Data Segment → VariableInformationSection[0]` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A valid table ID.`). |
| Intended violation of a negative test (correct) | Segment 100 is missing | [TC-013941](#tc-013941) | `(absent)` | TD-TC-013941.json | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Add Segment 100.`). |

<a id="test-data"></a>

## Test data - actual and expected, per test case

For each test case: its findings (actual value, where it is, what it should be), the test data as delivered (click to expand) and the expected test data - the same file with every change; each changed line ends with a `//` comment naming the defect id. Values in `<...>` must come from the client, BUYPASS or the previous response.

<a id="tc-010773"></a>

### TC-010773 (BR5_TS1_TC17) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8020` (Purchase reversal), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 15](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L15) · **Every field against ATL105:** [Result_MD_Folder/TC-010773.md](Result_MD_Folder/TC-010773.md) · **Step-by-step guide:** [TC-010773-Manual-Validation.md](Manual%20Validation/TC-010773-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Account Number is not valid | Test data defect | `6011821968912124` | [TD-TC-010773.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010773.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-09 | Account Number is not valid | Test data defect | `6011821968912124` | [TD-TC-010773.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010773.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-010773.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010773.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=102485AF67B3A021, 9F36=4D20, 9F37=3B0168E6, 95=8000008000` | [TD-TC-010773.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010773.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-010773.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010773.step1.purchase.json#L9), [TD-TC-010773.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010773.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-010773.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010773.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `107731`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `6011821968912124 / 3103` | [TD-TC-010773.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010773.step2.reversal.json#L14), [TD-TC-010773.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010773.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 6011821968912124=3103. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-010773.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "6011821968912124",
      "CardDiscretionaryBlockData": "310320118552681",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "107731",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601099C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608102485AF67B3A0219F2701809F3303E0F0C89F34035E03029F3501229F36024D209F37043B0168E69F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-010773.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "6011821968912124",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "310320118552681",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "107731",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601099C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608102485AF67B3A0219F2701809F3303E0F0C89F34035E03029F3501229F36024D209F37043B0168E69F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-010773.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "6011821968912124",
      "CardDiscretionaryBlockData": "3103",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "GWWWTW",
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

<details open><summary>Test data - expected, step 2: TD-TC-010773.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "6011821968912124",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "3103",  // INFO: the wire message sends AccountNumber '=' this value: 6011821968912124=3103
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('107731') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "GWWWTW",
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

<a id="tc-011015"></a>

### TC-011015 (BR5_TS7_TC10) - Single rule broken: Purchase/Capture -> Purchase Reversal with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8020` (Purchase reversal), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 230](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L230) · **Every field against ATL105:** [Result_MD_Folder/TC-011015.md](Result_MD_Folder/TC-011015.md) · **Step-by-step guide:** [TC-011015-Manual-Validation.md](Manual%20Validation/TC-011015-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Account Number is not valid | Test data defect | `6011102937042156` | [TD-TC-011015.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011015.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-011015.step1.purchase.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011015.step1.purchase.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| D-09 | Account Number is not valid | Test data defect | `6011102937042156` | [TD-TC-011015.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011015.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-09 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-011015.step2.reversal.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011015.step2.reversal.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-011015.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011015.step1.purchase.json#L9), [TD-TC-011015.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011015.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `1029` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-011015.step2.reversal.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011015.step2.reversal.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `110151`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `6011102937042156 / 2910` | [TD-TC-011015.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011015.step2.reversal.json#L14), [TD-TC-011015.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011015.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 6011102937042156=2910. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-011015.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "6011102937042156",
      "CardDiscretionaryBlockData": "1029",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "110151",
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

<details open><summary>Test data - expected, step 1: TD-TC-011015.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "6011102937042156",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "1029",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "110151",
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

<details><summary>Test data - actual, step 2: TD-TC-011015.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "6011102937042156",
      "CardDiscretionaryBlockData": "2910",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "WF6XKI",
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

<details open><summary>Test data - expected, step 2: TD-TC-011015.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "6011102937042156",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "2910",  // INFO: the wire message sends AccountNumber '=' this value: 6011102937042156=2910
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('110151') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "WF6XKI",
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

<a id="tc-011596"></a>

### TC-011596 (BR5_TS12_TC2) - Variable Information Indicator value not in its documented valid values

**Test name:** BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only Variable Information Indicator value not in its documented valid values → declined. **What the test does:** step 1 sends `3020` (POS Authorization Only), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 805](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L805) · **Every field against ATL105:** [Result_MD_Folder/TC-011596.md](Result_MD_Folder/TC-011596.md) · **Step-by-step guide:** [TC-011596-Manual-Validation.md](Manual%20Validation/TC-011596-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Account Number is not valid | Test data defect | `6011272762999950` | [TD-TC-011596.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011596.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `0927` | [TD-TC-011596.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011596.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| D-09 | The terminal is described two different ways in the same message | Test data defect | `Table 005 = 398, Table 031 = 12` | [TD-TC-011596.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011596.json#L27) → `Variable Information Data Segment → Table 005 and Table 031` | Keep Table 005 = 398 and change Table 031 to 07, which means contactless magnetic stripe read (no contact or contactless chip). Use a separate RFID terminal, not the hybrid chip terminal used by the other test cases. |
| Q-03 | The quote cited for p.422 is not word-for-word in ATL105 | Citation issue | `spec_basis[5]` = `p.422: "Variable Information Indicator: AN max 3"` | test case record [test_cases.jsonl line 805](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L805) → `spec_basis[5]` | Quote the text exactly as it appears on the page. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-011596.json line 56](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011596.json#L56) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=91ECB476F98F03E6, 9F36=3137, 9F37=51133C9D, 95=8000008000` | [TD-TC-011596.json line 59](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011596.json#L59) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-011596.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011596.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Table 005 value is not valid | Intended violation of a negative test (correct) | `398` | [TD-TC-011596.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011596.json#L27) → `Variable Information Data Segment → VariableInformationSection[3]` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A valid code.`). |
| N-01 | Variable Information Indicator 'AAA' is not an ATL105 table ID | Intended violation of a negative test (correct) | `AAA` | [TD-TC-011596.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011596.json#L27) → `Variable Information Data Segment → VariableInformationSection[0]` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A valid table ID.`). |

<details><summary>Test data - actual, step 1: TD-TC-011596.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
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
      "AccountNumber": "6011272762999950",
      "CardDiscretionaryBlockData": "0927",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "115961",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "051",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "AAA",
          "VariableInformationLength": "003",
          "VariableInformation": "000"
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
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "398"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601159C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260891ECB476F98F03E69F2701809F3303E0F0C89F34035E03029F3501229F360231379F370451133C9D9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-011596.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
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
      "AccountNumber": "6011272762999950",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "<Track 2 data after '=': 2709 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 2709 (YYMM), service code, discretionary data - from the client's test card
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "115961",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "051",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "AAA",
          "VariableInformationLength": "003",
          "VariableInformation": "000"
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
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "398"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601159C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260891ECB476F98F03E69F2701809F3303E0F0C89F34035E03029F3501229F360231379F370451133C9D9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-011597"></a>

### TC-011597 (BR5_TS29_TC1) - Variable Information Indicator one byte over its documented maximum length (3)

**Test name:** BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry Variable Information Indicator one byte over its documented maximum length (3) → declined. **What the test does:** step 1 sends `E020` (Balance Inquiry), expected Response Code `1`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 806](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L806) · **Every field against ATL105:** [Result_MD_Folder/TC-011597.md](Result_MD_Folder/TC-011597.md) · **Step-by-step guide:** [TC-011597-Manual-Validation.md](Manual%20Validation/TC-011597-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Account Number is not valid | Test data defect | `6011773442322943` | [TD-TC-011597.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011597.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-13 | Card Discretionary Block Data is not valid | Test data defect | `0432` | [TD-TC-011597.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011597.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData` | `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known. |
| Q-03 | The quote cited for p.422 is not word-for-word in ATL105 | Citation issue | `spec_basis[5]` = `p.422: "Variable Information Indicator: AN max 3"` | test case record [test_cases.jsonl line 806](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L806) → `spec_basis[5]` | Quote the text exactly as it appears on the page. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-011597.json line 56](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011597.json#L56) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=E55210B091FED32B, 9F36=7160, 9F37=C737A70C, 95=8000008000` | [TD-TC-011597.json line 59](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011597.json#L59) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-011597.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011597.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| N-01 | Table 005 value is not valid | Intended violation of a negative test (correct) | `981` | [TD-TC-011597.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011597.json#L27) → `Variable Information Data Segment → VariableInformationSection[3]` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A valid code.`). |
| N-01 | Variable Information Indicator 'AAAA' is not an ATL105 table ID | Intended violation of a negative test (correct) | `AAAA` | [TD-TC-011597.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011597.json#L27) → `Variable Information Data Segment → VariableInformationSection[0]` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `A valid table ID.`). |

<details><summary>Test data - actual, step 1: TD-TC-011597.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "068",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "E",
        "CardType": "020"
      },
      "AccountNumber": "6011773442322943",
      "CardDiscretionaryBlockData": "0432",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "115971",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "052",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "AAAA",
          "VariableInformationLength": "003",
          "VariableInformation": "000"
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
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "981"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601019C01319F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608E55210B091FED32B9F2701809F3303E0F0C89F34035E03029F3501229F360271609F3704C737A70C9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-011597.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "068",  // D-13/I-01: recalculate: 051 + length of the track data + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "E",
        "CardType": "020"
      },
      "AccountNumber": "6011773442322943",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "<Track 2 data after '=': 3204 + service code + discretionary data>",  // D-13: the card was read (Table 005) - send the track data after the '=': expiry 3204 (YYMM), service code, discretionary data - from the client's test card
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "115971",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "052",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "AAAA",
          "VariableInformationLength": "003",
          "VariableInformation": "000"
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
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "981"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601019C01319F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608E55210B091FED32B9F2701809F3303E0F0C89F34035E03029F3501229F360271609F3704C737A70C9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-011127"></a>

### TC-011127 (BR5_TS11_TC20) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3020` (POS Authorization Only), expected Response Code `2`; step 2 sends `0020` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 336](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L336) · **Every field against ATL105:** [Result_MD_Folder/TC-011127.md](Result_MD_Folder/TC-011127.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Account Number is not valid | Test data defect | `6011852176754164` | [TD-TC-011127.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-11 | Account Number is not valid | Test data defect | `6011852176754164` | [TD-TC-011127.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-11 | Card Label (Totals) is not valid | Test data defect | `DS  ` | [TD-TC-011127.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-011127.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-011127.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=312E0C77DDAE16F1, 9F36=037C, 9F37=9C3218AA, 95=8000008000` | [TD-TC-011127.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `GMRU94LB, 5ACRRUMP, JE68TQDM` | [TD-TC-011127.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-011127.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step1.auth-only.json#L9), [TD-TC-011127.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-011127.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `DS  ` | [TD-TC-011127.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `6011852176754164 / 2901` | [TD-TC-011127.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step2.completion.json#L14), [TD-TC-011127.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 6011852176754164=2901. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-011127.step1.auth-only.json (click to expand)</summary>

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
      "AccountNumber": "6011852176754164",
      "CardDiscretionaryBlockData": "290120169902780",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "111271",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601209C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608312E0C77DDAE16F19F2701809F3303E0F0C89F34035E03029F3501229F3602037C9F37049C3218AA9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-011127.step1.auth-only.json (changed lines end with //)</summary>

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
      "AccountNumber": "6011852176754164",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "290120169902780",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "111271",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601209C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608312E0C77DDAE16F19F2701809F3303E0F0C89F34035E03029F3501229F3602037C9F37049C3218AA9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-011127.step2.completion.json (click to expand)</summary>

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
      "AccountNumber": "6011852176754164",
      "CardDiscretionaryBlockData": "2901",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "111271",
      "ApprovalNumber": "IYHBXU",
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

<details open><summary>Test data - expected, step 2: TD-TC-011127.step2.completion.json (changed lines end with //)</summary>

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
      "AccountNumber": "6011852176754164",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "2901",  // INFO: the wire message sends AccountNumber '=' this value: 6011852176754164=2901
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "111271",
      "ApprovalNumber": "IYHBXU",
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

<details><summary>Test data - actual, step 3: TD-TC-011127.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "GMRU94LB",
      "SoftwareVersion": "5ACRRUMP",
      "FirmwareVersion": "JE68TQDM",
      "SequenceNumber": "111272",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "DS  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 3: TD-TC-011127.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "GMRU94LB",
      "SoftwareVersion": "5ACRRUMP",
      "FirmwareVersion": "JE68TQDM",
      "SequenceNumber": "111272",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "DS  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<a id="tc-011150"></a>

### TC-011150 (BR5_TS12_TC21) - Running total / state: Authorization Only -> Purchase/Capture -> Totals Request

**Test name:** BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `3020` (POS Authorization Only), expected Response Code `2`; step 2 sends `0020` (POS Purchase/Capture), expected Response Code `0`; step 3 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 359](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L359) · **Every field against ATL105:** [Result_MD_Folder/TC-011150.md](Result_MD_Folder/TC-011150.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Account Number is not valid | Test data defect | `6011211795728606` | [TD-TC-011150.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-11 | Account Number is not valid | Test data defect | `6011211795728606` | [TD-TC-011150.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-11 | Card Label (Totals) is not valid | Test data defect | `DS  ` | [TD-TC-011150.step3.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step3.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| D-01 | The totals do not match the transactions of the flow | Test data defect | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-011150.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step3.totals.json#L5) → `Totals Data Segment` | Count 00001, amount 00001500, grand total 00001500 |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-011150.step1.auth-only.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step1.auth-only.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=AD21A0F6B122DF32, 9F36=694B, 9F37=530E28F2, 95=8000008000` | [TD-TC-011150.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-04 | Contactless chip data reuses the contact tag set | Awaiting client input / run-time value | `22 tags, CVM 9F34 = 5E0302` | [TD-TC-011150.step1.auth-only.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step1.auth-only.json#L54) → `EMV Request Data Segment → EMVChipData` | Confirm the contactless chip data with a MasterCard contactless (M/Chip) kernel trace. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `VJ31FODB, D9J3I7SV, HCBO4UQN` | [TD-TC-011150.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step3.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-011150.step1.auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step1.auth-only.json#L9), [TD-TC-011150.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-05 | The completion of an EMV authorization carries no chip data | To confirm with BUYPASS / SME | `(absent)` | TD-TC-011150.step2.completion.json | Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130. |
| S-02 | The Authorization Only step has no AO bucket in the totals | To confirm with BUYPASS / SME | `DS  ` | [TD-TC-011150.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step3.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `6011211795728606 / 2706` | [TD-TC-011150.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step2.completion.json#L14), [TD-TC-011150.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 6011211795728606=2706. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-011150.step1.auth-only.json (click to expand)</summary>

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
      "AccountNumber": "6011211795728606",
      "CardDiscretionaryBlockData": "270620158835364",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "111501",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601099C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608AD21A0F6B122DF329F2701809F3303E0F0C89F34035E03029F3501229F3602694B9F3704530E28F29F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-011150.step1.auth-only.json (changed lines end with //)</summary>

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
      "AccountNumber": "6011211795728606",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "270620158835364",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "111501",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601099C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608AD21A0F6B122DF329F2701809F3303E0F0C89F34035E03029F3501229F3602694B9F3704530E28F29F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-011150.step2.completion.json (click to expand)</summary>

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
      "AccountNumber": "6011211795728606",
      "CardDiscretionaryBlockData": "2706",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "111501",
      "ApprovalNumber": "6A9G7N",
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

<details open><summary>Test data - expected, step 2: TD-TC-011150.step2.completion.json (changed lines end with //)</summary>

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
      "AccountNumber": "6011211795728606",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "2706",  // INFO: the wire message sends AccountNumber '=' this value: 6011211795728606=2706
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "111501",
      "ApprovalNumber": "6A9G7N",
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

<details><summary>Test data - actual, step 3: TD-TC-011150.step3.totals.json (click to expand)</summary>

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
      "HardwareVersion": "VJ31FODB",
      "SoftwareVersion": "D9J3I7SV",
      "FirmwareVersion": "HCBO4UQN",
      "SequenceNumber": "111502",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "DS  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 3: TD-TC-011150.step3.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "VJ31FODB",
      "SoftwareVersion": "D9J3I7SV",
      "FirmwareVersion": "HCBO4UQN",
      "SequenceNumber": "111502",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "DS  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<a id="tc-010759"></a>

### TC-010759 (BR5_TS1_TC3) - Happy path: Purchase/Capture approved

**Test name:** BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 1](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L1) · **Every field against ATL105:** [Result_MD_Folder/TC-010759.md](Result_MD_Folder/TC-010759.md) · **Step-by-step guide:** [TC-010759-Manual-Validation.md](Manual%20Validation/TC-010759-Manual-Validation.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Account Number is not valid | Test data defect | `6011732442251890` | [TD-TC-010759.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010759.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-010759.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010759.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=F7B429167C947948, 9F36=A22E, 9F37=5DEFFCA0, 95=8000008000` | [TD-TC-010759.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010759.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-010759.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010759.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |

<details><summary>Test data - actual, step 1: TD-TC-010759.json (click to expand)</summary>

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
      "AccountNumber": "6011732442251890",
      "CardDiscretionaryBlockData": "320820158451887",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "107591",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601099C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608F7B429167C9479489F2701809F3303E0F0C89F34035E03029F3501229F3602A22E9F37045DEFFCA09F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-010759.json (changed lines end with //)</summary>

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
      "AccountNumber": "6011732442251890",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "320820158451887",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "107591",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601099C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608F7B429167C9479489F2701809F3303E0F0C89F34035E03029F3501229F3602A22E9F37045DEFFCA09F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-010791"></a>

### TC-010791 (BR5_TS1_TC35) - Running total / state: Purchase/Capture approved -> Totals Request

**Test name:** BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 33](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L33) · **Every field against ATL105:** [Result_MD_Folder/TC-010791.md](Result_MD_Folder/TC-010791.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Account Number is not valid | Test data defect | `6011200466338597` | [TD-TC-010791.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010791.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-11 | Card Label (Totals) is not valid | Test data defect | `DS  ` | [TD-TC-010791.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010791.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-010791.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010791.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=80EB8E46180A506C, 9F36=1FA9, 9F37=53F9E041, 95=8000008000` | [TD-TC-010791.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010791.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `7O2JSO4M, QL06IND2, N0J7MMC6` | [TD-TC-010791.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010791.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-010791.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010791.step1.purchase.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |

<details><summary>Test data - actual, step 1: TD-TC-010791.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "6011200466338597",
      "CardDiscretionaryBlockData": "320720167805565",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "107911",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601019C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260880EB8E46180A506C9F2701809F3303E0F0C89F34035E03029F3501229F36021FA99F370453F9E0419F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-010791.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "6011200466338597",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "320720167805565",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "107911",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601019C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260880EB8E46180A506C9F2701809F3303E0F0C89F34035E03029F3501229F36021FA99F370453F9E0419F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-010791.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "7O2JSO4M",
      "SoftwareVersion": "QL06IND2",
      "FirmwareVersion": "N0J7MMC6",
      "SequenceNumber": "107912",
      "CurrencyCode": "840",
      "GrandTotal": "00001500",
      "CardLabel": "DS  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00001500"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-010791.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "7O2JSO4M",
      "SoftwareVersion": "QL06IND2",
      "FirmwareVersion": "N0J7MMC6",
      "SequenceNumber": "107912",
      "CurrencyCode": "840",
      "GrandTotal": "00001500",
      "CardLabel": "DS  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00001500"
    }
  }
}
```

</details>

<a id="tc-011002"></a>

### TC-011002 (BR5_TS7_TC1) - Happy path: Purchase/Capture approved

**Test name:** BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 221](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L221) · **Every field against ATL105:** [Result_MD_Folder/TC-011002.md](Result_MD_Folder/TC-011002.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Account Number is not valid | Test data defect | `6011739783705699` | [TD-TC-011002.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011002.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-11 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049` | [TD-TC-011002.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011002.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| Q-03 | The quote cited for p.153 is not word-for-word in ATL105 | Citation issue | `spec_basis[12]` = `p.153: "stored credential POS Entry Mode value of '10'"` | test case record [test_cases.jsonl line 221](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L221) → `spec_basis[12]` | Quote the text exactly as it appears on the page. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-011002.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011002.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0527` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |

<details><summary>Test data - actual, step 1: TD-TC-011002.json (click to expand)</summary>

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
      "AccountNumber": "6011739783705699",
      "CardDiscretionaryBlockData": "0527",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "110021",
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

<details open><summary>Test data - expected, step 1: TD-TC-011002.json (changed lines end with //)</summary>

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
      "AccountNumber": "6011739783705699",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "0527",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "110021",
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

<a id="tc-013941"></a>

### TC-013941 (BR5_TS21_TC1) - required segment 100 Standard Message Data Segment omitted

**Test name:** BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return required Standard Message Data Segment omitted → declined. **What the test does:** step 1 sends `` (?), expected Response Code `1`.

**Status:** `ready` · **AI result:** REVIEW - Yes, after the points to confirm are answered · **Test case record:** [test_cases.jsonl line 807](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L807) · **Every field against ATL105:** [Result_MD_Folder/TC-013941.md](Result_MD_Folder/TC-013941.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| C-07 | The 'different terminal' is a generated value not set up at BUYPASS | To confirm with BUYPASS / SME | `None` | [TD-TC-013941.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-013941.json) → `Standard Message Data Segment → TerminalIdentifier` | Use a second real terminal of the same merchant. |
| N-01 | Segment 100 is missing | Intended violation of a negative test (correct) | `(absent)` | TD-TC-013941.json | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `Add Segment 100.`). |

<details><summary>Test data - actual, step 1: TD-TC-013941.json (click to expand)</summary>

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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601139C01209F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26087AC1F715EFF16F5F9F2701809F3303E0F0C89F34035E03029F3501229F36027A509F37048A841ED69F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-013941.json (changed lines end with //)</summary>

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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601139C01209F02060000000000009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26087AC1F715EFF16F5F9F2701809F3303E0F0C89F34035E03029F3501229F36027A509F37048A841ED69F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-011280"></a>

### TC-011280 (BR5_TS19_TC4) - Single rule broken: Mail/Phone Authorization Only -> Mail/Phone Purchase with Sequence Number not matching the original -> declined

**Test name:** BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm). **What the test does:** step 1 sends `B020` (Mail/Phone Authorization Only), expected Response Code `2`; step 2 sends `6020` (Mail/Phone Purchase), expected Response Code `1`.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 489](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L489) · **Every field against ATL105:** [Result_MD_Folder/TC-011280.md](Result_MD_Folder/TC-011280.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-09 | Account Number is not valid | Test data defect | `6011113371390969` | [TD-TC-011280.step1.moto-auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011280.step1.moto-auth-only.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-09 | Account Number is not valid | Test data defect | `6011113371390969` | [TD-TC-011280.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011280.step2.completion.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-011280.step1.moto-auth-only.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011280.step1.moto-auth-only.json#L9), [TD-TC-011280.step2.completion.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011280.step2.completion.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-05 | Completion of a Mail/Phone Authorization Only: Transaction Type to confirm | To confirm with BUYPASS / SME | `6020` | [TD-TC-011280.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011280.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode` | Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0. |
| N-01 | Step 2: same sequence number as the original - check failed | Intended violation of a negative test (correct) | `000002` | [TD-TC-011280.step2.completion.json line 22](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011280.step2.completion.json#L22) → `Standard Message Data Segment → SequenceNumber` | Keep it - this is the one rule this negative test breaks on purpose (a valid message would have `112801`). |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `6011113371390969 / 3111` | [TD-TC-011280.step2.completion.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011280.step2.completion.json#L14), [TD-TC-011280.step2.completion.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011280.step2.completion.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 6011113371390969=3111. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-011280.step1.moto-auth-only.json (click to expand)</summary>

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
      "AccountNumber": "6011113371390969",
      "CardDiscretionaryBlockData": "1131",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "112801",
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

<details open><summary>Test data - expected, step 1: TD-TC-011280.step1.moto-auth-only.json (changed lines end with //)</summary>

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
      "AccountNumber": "6011113371390969",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "1131",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "112801",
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

<details><summary>Test data - actual, step 2: TD-TC-011280.step2.completion.json (click to expand)</summary>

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
      "AccountNumber": "6011113371390969",
      "CardDiscretionaryBlockData": "3111",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",
      "ApprovalNumber": "6FT1O4",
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

<details open><summary>Test data - expected, step 2: TD-TC-011280.step2.completion.json (changed lines end with //)</summary>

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
      "AccountNumber": "6011113371390969",  // D-09: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "3111",  // INFO: the wire message sends AccountNumber '=' this value: 6011113371390969=3111
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "000002",  // N-01: different from step 1 ('112801') on purpose - the rule this negative test breaks; keep
      "ApprovalNumber": "6FT1O4",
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

<a id="tc-010780"></a>

### TC-010780 (BR5_TS1_TC24) - Valid flow: Purchase/Capture -> Purchase Reversal

**Test name:** BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`; step 2 sends `8020` (Purchase reversal), expected Response Code 0/2.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 22](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L22) · **Every field against ATL105:** [Result_MD_Folder/TC-010780.md](Result_MD_Folder/TC-010780.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Account Number is not valid | Test data defect | `6011413061414982` | [TD-TC-010780.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010780.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-11 | Account Number is not valid | Test data defect | `6011413061414982` | [TD-TC-010780.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010780.step2.reversal.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| C-04 | The test case accepts several Response Codes instead of one | Test case issue to correct | `expected_response.response_code (step 2)` = `null` | test case record [test_cases.jsonl line 22](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L22) → `expected_response.response_code (step 2)` | State the one expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-010780.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010780.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=89922785E74AA8BC, 9F36=145F, 9F37=3EBFB86B, 95=8000008000` | [TD-TC-010780.step1.purchase.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010780.step1.purchase.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-010780.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010780.step1.purchase.json#L9), [TD-TC-010780.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010780.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| INFO | Join Account Number and expiry with '=' in the wire message | Information | `6011413061414982 / 2801` | [TD-TC-010780.step2.reversal.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010780.step2.reversal.json#L14), [TD-TC-010780.step2.reversal.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010780.step2.reversal.json#L15) → `AccountNumber, CardDiscretionaryBlockData` | The message builder sends 6011413061414982=2801. No change in the test data. |

<details><summary>Test data - actual, step 1: TD-TC-010780.step1.purchase.json (click to expand)</summary>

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
      "AccountNumber": "6011413061414982",
      "CardDiscretionaryBlockData": "280120184075402",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "107801",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601039C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260889922785E74AA8BC9F2701809F3303E0F0C89F34035E03029F3501229F3602145F9F37043EBFB86B9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-010780.step1.purchase.json (changed lines end with //)</summary>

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
      "AccountNumber": "6011413061414982",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "280120184075402",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "107801",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601039C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260889922785E74AA8BC9F2701809F3303E0F0C89F34035E03029F3501229F3602145F9F37043EBFB86B9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-010780.step2.reversal.json (click to expand)</summary>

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
      "AccountNumber": "6011413061414982",
      "CardDiscretionaryBlockData": "2801",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "107801",
      "ApprovalNumber": "3WBQD9",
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

<details open><summary>Test data - expected, step 2: TD-TC-010780.step2.reversal.json (changed lines end with //)</summary>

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
      "AccountNumber": "6011413061414982",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "2801",  // INFO: the wire message sends AccountNumber '=' this value: 6011413061414982=2801
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "107801",
      "ApprovalNumber": "3WBQD9",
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

<a id="tc-010792"></a>

### TC-010792 (BR5_TS1_TC36) - Interaction (pairwise): Purchase/Capture on a POS terminal with online pin

**Test name:** BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture on a POS terminal with online pin → approved. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 34](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L34) · **Every field against ATL105:** [Result_MD_Folder/TC-010792.md](Result_MD_Folder/TC-010792.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Account Number is not valid | Test data defect | `6011732442251890` | [TD-TC-010792.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010792.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-010792.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010792.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=5EB93B524842CB6C, 9F36=8054, 9F37=D18AE3F9, 95=8000048000` | [TD-TC-010792.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010792.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-010792.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010792.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-12 | Declared stand-in (awaiting_client_value): Encrypted PIN Block Data | Awaiting client input / run-time value | `7B8798D87DCBE546BD6AE8B759EB6D83A095` | [TD-TC-010792.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010792.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData` | Client to supply the value; recalculate the segment length when it is filled in. |

<details><summary>Test data - actual, step 1: TD-TC-010792.json (click to expand)</summary>

```json
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "119",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "6011732442251890",
      "CardDiscretionaryBlockData": "320820158451887",
      "EncryptedPINBlockData": "7B8798D87DCBE546BD6AE8B759EB6D83A095",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "107921",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000480009A032601279C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26085EB93B524842CB6C9F2701809F3303E0F0C89F34034203009F3501229F360280549F3704D18AE3F99F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-010792.json (changed lines end with //)</summary>

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "119",  // I-01: recalculate: 106 + length of the real Terminal Identifier
      "InformationByte": "0",
      "TerminalIdentifier": "<Terminal Identifier assigned by BUYPASS>",  // I-01: placeholder - use the Terminal Identifier BUYPASS assigned to this terminal
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "6011732442251890",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "320820158451887",
      "EncryptedPINBlockData": "7B8798D87DCBE546BD6AE8B759EB6D83A095",  // I-12: Client to supply the value; recalculate the segment length when it is filled in.
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "107921",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000480009A032601279C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26085EB93B524842CB6C9F2701809F3303E0F0C89F34034203009F3501229F360280549F3704D18AE3F99F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-010799"></a>

### TC-010799 (BR5_TS1_TC43) - Response / oracle check: Purchase/Capture sending Table 034 Name Verification Service (NVS) Information -> response table checked

**Test name:** BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Name Verification Service (NVS) Information, response table checked → approved. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 41](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L41) · **Every field against ATL105:** [Result_MD_Folder/TC-010799.md](Result_MD_Folder/TC-010799.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Account Number is not valid | Test data defect | `6011732442251890` | [TD-TC-010799.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010799.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-010799.json line 56](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010799.json#L56) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=CC8ADFA0E2A0E0CD, 9F36=E1FD, 9F37=8C137495, 95=8000008000` | [TD-TC-010799.json line 59](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010799.json#L59) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-010799.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010799.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| I-10 | AVS data (Table 003) is not in the test data yet - the test case waits for client data | Awaiting client input / run-time value | `Segment 111 tables sent: 005, 030, 031, 034; expected back: Segment 112 Table 003 AVS or NVS or Both Information` | [TD-TC-010799.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010799.json#L27) → `Variable Information Data Segment` | Send Table 003 in Segment 111 with the cardholder's ZIP Code (5 characters + 4 spaces, or ZIP+4) and street address (up to 20 characters) from the client's test card data, recalculate the Segment 111 length and assert the AVS result in Segment 112 Table 003 - or drop the AVS expectation. AVS is used primarily for non-face-to-face transactions (mail/phone order, CAT), so confirm the card-present variants with BUYPASS. |

<details><summary>Test data - actual, step 1: TD-TC-010799.json (click to expand)</summary>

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
      "AccountNumber": "6011732442251890",
      "CardDiscretionaryBlockData": "320820158451887",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "107991",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "118",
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
          "VariableInformationIndicator": "034",
          "VariableInformationLength": "070",
          "VariableInformation": "2042434121791533537557802608503333679144829750347336658557377167655370"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601169C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608CC8ADFA0E2A0E0CD9F2701809F3303E0F0C89F34035E03029F3501229F3602E1FD9F37048C1374959F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-010799.json (changed lines end with //)</summary>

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
      "AccountNumber": "6011732442251890",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "320820158451887",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "107991",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "118",  // I-10: recalculate: 118 + 6 + length of the Table 003 data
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
          "VariableInformationIndicator": "034",
          "VariableInformationLength": "070",
          "VariableInformation": "2042434121791533537557802608503333679144829750347336658557377167655370"
        },
        {  // I-10: Table 003 AVS Information - the request initiates the AVS result the test expects back
          "VariableInformationIndicator": "003",
          "VariableInformationLength": "<length of the AVS data, up to 029>",
          "VariableInformation": "<ZIP Code + 4 spaces, or ZIP+4><street address, up to 20 characters>"  // the cardholder's billing address - client test card data (Appendix I)
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "147",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601169C01009F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608CC8ADFA0E2A0E0CD9F2701809F3303E0F0C89F34035E03029F3501229F3602E1FD9F37048C1374959F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<a id="tc-011020"></a>

### TC-011020 (BR5_TS7_TC15) - Decision table: Purchase/Capture with cvv2 = true

**Test name:** BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture with cvv2 = true → approved. **What the test does:** step 1 sends `0020` (POS Purchase/Capture), expected Response Code `0`.

**Status:** `needs_client_input` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 235](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L235) · **Every field against ATL105:** [Result_MD_Folder/TC-011020.md](Result_MD_Folder/TC-011020.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Account Number is not valid | Test data defect | `6011739783705699` | [TD-TC-011020.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011020.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-11 | The Credential on File indicators are missing | Test data defect | `tables sent: 005, 031, 030, 032, 049, 004` | [TD-TC-011020.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011020.json#L27) → `Variable Information Data Segment` | Add Table 056 sub-table 09 (MasterCard MIT/CIT category). |
| Q-03 | The quote cited for p.572 is not word-for-word in ATL105 | Citation issue | `spec_basis[2]` = `p.572: "Length Sub-Table an1 Valid Values:"1" = FD uComm Gateway Data"` | test case record [test_cases.jsonl line 235](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L235) → `spec_basis[2]` | Quote the text exactly as it appears on the page. |
| Q-03 | The quote cited for p.632 is not word-for-word in ATL105 | Citation issue | `spec_basis[4]` = p.632: "0 = False 1 = True Sub Table ID "04" Local Tax Included Indicator Field Attributes Description Sub-Table an2 Fixed Value:" | test case record [test_cases.jsonl line 235](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L235) → `spec_basis[4]` | Quote the text exactly as it appears on the page. |
| Q-03 | The quote cited for p.633 is not word-for-word in ATL105 | Citation issue | `spec_basis[5]` = p.633: "Sub Table ID "10" Other Tax Included Indicator Field Attributes Description Sub-Table an2 Fixed Value:" | test case record [test_cases.jsonl line 235](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L235) → `spec_basis[5]` | Quote the text exactly as it appears on the page. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-011020.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011020.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-01 | Expiry format for stored credentials is not stated | To confirm with BUYPASS / SME | `0527` | Card Discretionary Block Data (entry mode 10 steps) | Confirm the expiry format for entry mode 10 with BUYPASS. |
| C-08 | Same request as TC-011019 (BR5_TS7_TC14) | To confirm with BUYPASS / SME | `expected 0 vs 0` | TD-TC-011020.json vs TD-TC-011019.json | Check the difference on the device / in the response; optionally use another card. |

<details><summary>Test data - actual, step 1: TD-TC-011020.json (click to expand)</summary>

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
      "AccountNumber": "6011739783705699",
      "CardDiscretionaryBlockData": "0527",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "110201",
      "ApprovalNumber": "",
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
          "VariableInformationLength": "003",
          "VariableInformation": "782"
        }
      ]
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-011020.json (changed lines end with //)</summary>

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
      "AccountNumber": "6011739783705699",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "0527",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "110201",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {  // D-11: Add Table 056 sub-table 09 (MasterCard MIT/CIT category).
      "SegmentType": "111",
      "SegmentLength": "073",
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
          "VariableInformationLength": "003",
          "VariableInformation": "782"
        }
      ]
    }
  }
}
```

</details>

<a id="tc-011327"></a>

### TC-011327 (BR5_TS21_TC8) - Running total / state: Merchandise Return approved -> Totals Request

**Test name:** BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved. **What the test does:** step 1 sends `7020` (Merchandise return), expected Response Code 0/2; step 2 sends `` (?), expected Response Code 5/6/B/D/N/W.

**Status:** `requires_review` · **AI result:** FAIL - No - fix the defects first · **Test case record:** [test_cases.jsonl line 536](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L536) · **Every field against ATL105:** [Result_MD_Folder/TC-011327.md](Result_MD_Folder/TC-011327.md)

| Id | Finding | Kind | Actual | Where | Expected |
|---|---|---|---|---|---|
| D-11 | Account Number is not valid | Test data defect | `6011159098110503` | [TD-TC-011327.step1.return.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011327.step1.return.json#L14) → `Standard Message Data Segment → AccountNumber` | A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule). |
| D-11 | Card Label (Totals) is not valid | Test data defect | `DS  ` | [TD-TC-011327.step2.totals.json line 20](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011327.step2.totals.json#L20) → `Totals Data Segment → CardLabel` | A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket. |
| C-04 | The test case does not state the expected Response Code | Test case issue to correct | `step 1 expected_response` = `null` | test case record [test_cases.jsonl line 536](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L536) → `step 1 expected_response` | State the expected Response Code for this transaction type (from BUYPASS or a reference run). |
| I-04 | The CA Public Key File Checksum is a sample value | Awaiting client input / run-time value | `2012091700000100000102171` | [TD-TC-011327.step1.return.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011327.step1.return.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum` | Confirm the checksum of the host's current CA Public Key file before execution. |
| I-04 | Cryptogram, ATC, unpredictable number, TVR and IAD are generated placeholders | Awaiting client input / run-time value | `9F26=4D281231640E48F6, 9F36=8E35, 9F37=772472C6, 95=8000008000` | [TD-TC-011327.step1.return.json line 54](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011327.step1.return.json#L54) → `EMV Request Data Segment → EMVChipData` | Produce the chip data with a card simulator / HSM before execution. |
| I-05 | The device version fields of the Totals Request are generated values | Awaiting client input / run-time value | `3KO5AAV2, WQMH6BX7, UBTAB99M` | [TD-TC-011327.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011327.step2.totals.json#L5) → `Totals Data Segment` | Use the versions of the certified device that runs the test. |
| I-01 | The Terminal Identifier is a placeholder | Awaiting client input / run-time value | `JX41894821001` | [TD-TC-011327.step1.return.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011327.step1.return.json#L9) → `Standard Message Data Segment → TerminalIdentifier` | Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier. |
| S-06 | The totals do not match the transactions of the flow | To confirm with BUYPASS / SME | `count 00001, amount 00000000, grand total 00000000` | [TD-TC-011327.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011327.step2.totals.json#L5) → `Totals Data Segment` | Confirm with BUYPASS how a negative net amount is reported in the Totals Request. |

<details><summary>Test data - actual, step 1: TD-TC-011327.step1.return.json (click to expand)</summary>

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
      "AccountNumber": "6011159098110503",
      "CardDiscretionaryBlockData": "300420115359013",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "113271",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601159C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26084D281231640E48F69F2701809F3303E0F0C89F34035E03029F3501229F36028E359F3704772472C69F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 1: TD-TC-011327.step1.return.json (changed lines end with //)</summary>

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
      "AccountNumber": "6011159098110503",  // D-11: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
      "CardDiscretionaryBlockData": "300420115359013",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "113271",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601159C01209F02060000000015009F03060000000000009F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26084D281231640E48F69F2701809F3303E0F0C89F34035E03029F3501229F36028E359F3704772472C69F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

</details>

<details><summary>Test data - actual, step 2: TD-TC-011327.step2.totals.json (click to expand)</summary>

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
      "HardwareVersion": "3KO5AAV2",
      "SoftwareVersion": "WQMH6BX7",
      "FirmwareVersion": "UBTAB99M",
      "SequenceNumber": "113272",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "DS  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

<details open><summary>Test data - expected, step 2: TD-TC-011327.step2.totals.json (changed lines end with //)</summary>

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
      "HardwareVersion": "3KO5AAV2",
      "SoftwareVersion": "WQMH6BX7",
      "FirmwareVersion": "UBTAB99M",
      "SequenceNumber": "113272",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "DS  ",  // D-11: A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

</details>

## How to demonstrate the defects during the BA discussion

1. **Other negative tests that break a second rule besides the one under test** - open [TC-010773](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L15) and read the test name and objective, then open [TD-TC-010773.step1.purchase.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010773.step1.purchase.json#L14) → `Standard Message Data Segment → AccountNumber`: actual `6011821968912124`; expected: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
2. **Card read from the chip or stripe, but the card data is only an MMYY expiry** - open [TC-011596](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L805) and read the test name and objective, then open [TD-TC-011596.json line 15](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011596.json#L15) → `Standard Message Data Segment → CardDiscretionaryBlockData`: actual `0927`; expected: `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.
3. **Totals Request does not match the transactions of the flow** - open [TC-011127](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L336) and read the test name and objective, then open [TD-TC-011127.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step3.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Count 00001, amount 00001500, grand total 00001500
4. **The Terminal Identifier is a generated placeholder, yet the test cases are marked ready** - open [TC-010773](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L15) and read the test name and objective, then open [TD-TC-010773.step1.purchase.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010773.step1.purchase.json#L9), [TD-TC-010773.step2.reversal.json line 9](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010773.step2.reversal.json#L9) → `Standard Message Data Segment → TerminalIdentifier`: actual `JX41894821001`; expected: Client/BUYPASS to supply the real Terminal Identifier for this merchant and confirm its location. Then recalculate the Segment 100 Segment Length of each step: the length minus 13 (this placeholder) plus the length of the real Terminal Identifier.
5. **Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)** - open [TC-011127](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L336) and read the test name and objective, then open [TD-TC-011127.step1.auth-only.json line 14](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step1.auth-only.json#L14) → `Standard Message Data Segment → AccountNumber`: actual `6011852176754164`; expected: A value that meets: Up to 24 characters; valid check digit and MasterCard range 51-55 / 2221-2720 (card-industry rule).
6. **'Different terminal' negative tests use a terminal BUYPASS does not know** - open [TC-013941](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L807) and read the test name and objective, then open [TD-TC-013941.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-013941.json) → `Standard Message Data Segment → TerminalIdentifier`: actual `None`; expected: Use a second real terminal of the same merchant.
7. **Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed** - open [TC-011280](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L489) and read the test name and objective, then open [TD-TC-011280.step2.completion.json line 10](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011280.step2.completion.json#L10) → `Standard Message Data Segment → PromptCode`: actual `6020`; expected: Confirm with BUYPASS whether a Mail/Phone Authorization Only is completed with Transaction Type 6 or 0.
8. **EMV chip data is generated, not captured from a card or simulator** - open [TC-010773](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L15) and read the test name and objective, then open [TD-TC-010773.step1.purchase.json line 51](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010773.step1.purchase.json#L51) → `EMV Request Data Segment → CAPublicKeyFileChecksum`: actual `2012091700000100000102171`; expected: Confirm the checksum of the host's current CA Public Key file before execution.
9. **Expiry format for stored credentials (entry mode 10) not stated** - open [TC-011015](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L230) and read the test name and objective, then open Card Discretionary Block Data (entry mode 10 steps): actual `1029`; expected: Confirm the expiry format for entry mode 10 with BUYPASS.
10. **Other points to confirm** - open [TC-011127](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L336) and read the test name and objective, then open TD-TC-011127.step2.completion.json: actual `(absent)`; expected: Confirm with BUYPASS whether a completion of an EMV authorization is sent without Segment 130.
11. **Totals Request device versions are generated placeholders** - open [TC-011127](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L336) and read the test name and objective, then open [TD-TC-011127.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step3.totals.json#L5) → `Totals Data Segment`: actual `GMRU94LB, 5ACRRUMP, JE68TQDM`; expected: Use the versions of the certified device that runs the test.
12. **Totals: Authorization Only (AO) bucket after the flow** - open [TC-011127](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L336) and read the test name and objective, then open [TD-TC-011127.step3.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step3.totals.json#L5) → `Totals Data Segment`: actual `DS  `; expected: Confirm with BUYPASS whether the AO bucket is sent after the authorization is completed.
13. **Expected Response Code not stated for a step, or several codes accepted** - open [TC-010780](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L22) and read the test name and objective, then open test case record [test_cases.jsonl line 22](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L22) → `expected_response.response_code (step 2)`: actual `expected_response.response_code (step 2)` = `null`; expected: State the one expected Response Code for this transaction type (from BUYPASS or a reference run).
14. **Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value)** - open [TC-010792](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L34) and read the test name and objective, then open [TD-TC-010792.json line 16](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010792.json#L16) → `Standard Message Data Segment → EncryptedPINBlockData`: actual `7B8798D87DCBE546BD6AE8B759EB6D83A095`; expected: Client to supply the value; recalculate the segment length when it is filled in.
15. **Claimed table not in the test data yet - the test case lists it as client data to supply** - open [TC-010799](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L41) and read the test name and objective, then open [TD-TC-010799.json line 27](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010799.json#L27) → `Variable Information Data Segment`: actual `Segment 111 tables sent: 005, 030, 031, 034; expected back: Segment 112 Table 003 AVS or NVS or Both Information`; expected: Send Table 003 in Segment 111 with the cardholder's ZIP Code (5 characters + 4 spaces, or ZIP+4) and street address (up to 20 characters) from the client's test card data, recalculate the Segment 111 length and assert the AVS result in Segment 112 Table 003 - or drop the AVS expectation. AVS is used primarily for non-face-to-face transactions (mail/phone order, CAT), so confirm the card-present variants with BUYPASS.
16. **Same request as another test case (difference only on the device / response side)** - open [TC-011020](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L235) and read the test name and objective, then open TD-TC-011020.json vs TD-TC-011019.json: actual `expected 0 vs 0`; expected: Check the difference on the device / in the response; optionally use another card.
17. **Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts** - open [TC-011327](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L536) and read the test name and objective, then open [TD-TC-011327.step2.totals.json line 5](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011327.step2.totals.json#L5) → `Totals Data Segment`: actual `count 00001, amount 00000000, grand total 00000000`; expected: Confirm with BUYPASS how a negative net amount is reported in the Totals Request.
18. **ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context** - open [TC-011596](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L805) and read the test name and objective, then open test case record [test_cases.jsonl line 805](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl#L805) → `spec_basis[5]`: actual `spec_basis[5]` = `p.422: "Variable Information Indicator: AN max 3"`; expected: Quote the text exactly as it appears on the page.

## Summary for BA

**18 defects in 16 of the 16 test cases; 5 of them are high priority.**

High priority:

- Other negative tests that break a second rule besides the one under test - 5 test case(s) (also in 27-11 (3 test cases)).
- Card read from the chip or stripe, but the card data is only an MMYY expiry - 2 test case(s) (also in 27-11 (4 test cases)).
- Totals Request does not match the transactions of the flow - 2 test case(s) (also in 27-11 (28 test cases)).
- The Terminal Identifier is a generated placeholder, yet the test cases are marked ready - 15 test case(s) (also in 27-11 (838 test cases)).
- Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) - 10 test case(s) (also in 27-11 (11 test cases)).

Medium and low priority: 'Different terminal' negative tests use a terminal BUYPASS does not know (1); Mail/Phone Authorization Only completed with Transaction Type 6 - the code is to be confirmed (1); EMV chip data is generated, not captured from a card or simulator (11); Expiry format for stored credentials (entry mode 10) not stated (3); Other points to confirm (2); Totals Request device versions are generated placeholders (4); Totals: Authorization Only (AO) bucket after the flow (2); Expected Response Code not stated for a step, or several codes accepted (2); Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) (1); Claimed table not in the test data yet - the test case lists it as client data to supply (1); Same request as another test case (difference only on the device / response side) (1); Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts (1); ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context (4).

The risk is misleading test results and coverage, not a demonstrated host defect: the requests must match the scenario each test claims, and nothing can run before the real client values are supplied.

## ATL105 v2026-5 compendium grounding

The validator quotes the ATL105 specification text of release 2026-4 (above). Every defect kind of this sheet is also linked to the rules of the BUYPASS ATL105 v2026-5 Reference Compendium (847 rules, recorded in `knowledge_base/atl105_knowledge.db`). **Basis** = the compendium rule states the requirement the defect checks; **related** = rules to read with the finding; **outside the compendium** = the requirement is in a chapter the compendium does not cover, so the 2026-4 text quoted above is the only basis. Each rule id below was checked against the knowledge base when this sheet was written.

| Defect id | Defect | Test cases in the run | Compendium basis (v2026-5) | Related rules | Outside the compendium |
|---|---|---:|---|---|---|
| D-09 | A negative test breaks more than the one rule it is meant to break | 272 | - | VARINFO-RULE-044, ELEM-A-RULE-112, CODE-RULE-033, ELEM-A-RULE-016 | - |
| D-13 | Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '=' | 7 | ELEM-A-RULE-010, ELEM-A-RULE-036 | VARINFO-RULE-013, ELEM-A-RULE-012 | - |
| D-01 | Totals Request: card bucket count/amount does not match the transactions of the flow | 28 | CODE-RULE-052, CODE-RULE-053, SEG-RULE-058, SEG-RULE-059 | SEG-RULE-057 | - |
| C-03 | Test case marked 'ready' although its Terminal Identifier is a placeholder | 1 | - | ELEM-A-RULE-111, ELEM-A-RULE-112, SEG-RULE-008 | - |
| I-01 | Terminal Identifier is a generated placeholder | 818 | - | ELEM-A-RULE-111, ELEM-A-RULE-112, SEG-RULE-008 | - |
| D-11 | Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator) | 545 | - | SEG-RULE-007, SEG-RULE-012, VARINFO-RULE-013, VARINFO-RULE-044, VARINFO-RULE-098, VARINFO-RULE-059, SEG-RULE-116 | - |
| C-07 | 'Different terminal' negative uses a generated terminal that is not set up at BUYPASS | 51 | - | ELEM-A-RULE-112, CODE-RULE-033, VARINFO-RULE-084 | - |
| S-05 | Other points to confirm | 86 | - | - | - |
| I-04 | EMV chip data is generated, not from a card / simulator | 243 | - | SEG-RULE-116, ELEM-B-RULE-083 | - |
| C-04 | Expected Response Code not stated for a step, or several codes accepted | 294 | - | ELEM-A-RULE-090, ELEM-A-RULE-091, ELEM-A-RULE-092 | - |
| I-05 | Totals Request device versions are generated placeholders | 74 | - | SEG-RULE-055, SEG-RULE-056 | - |
| I-12 | Declared client value: a provisional stand-in in the element's own layout until the client supplies the real value (test_data_meta valueSubstitutions, kind awaiting_client_value) | 104 | - | SEG-RULE-073, SEG-RULE-002 | - |
| I-10 | Claimed table not in the test data yet - the test case lists it as client data to supply | 8 | - | - | - |
| S-01 | Expiry format for stored credentials (entry mode 10) not stated | 94 | - | CODE-RULE-024, VARINFO-RULE-060, ELEM-A-RULE-036, ELEM-A-RULE-016 | - |
| C-08 | Same request as another test case (difference only on the device / response side) | 1 | - | - | - |
| S-02 | Totals: Authorization Only (AO) bucket after the flow | 10 | - | CODE-RULE-053, SEG-RULE-058 | - |
| S-06 | Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts | 8 | - | CODE-RULE-052 | - |
| Q-03 | Quote is not word-for-word | 49 | - | - | - |
| Q-04 | Citation or device checkpoint from an unrelated section or document | 51 | - | - | - |

Basis rules, word for word from the compendium:

- **ELEM-A-RULE-010** (compendium p.79; spec p13-24, p13-31): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31"
- **ELEM-A-RULE-036** (compendium p.80; spec p13-32): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32"
- **CODE-RULE-052** (compendium p.292; spec p9-8): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8"
- **CODE-RULE-053** (compendium p.292; spec p9-8): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8"
- **SEG-RULE-058** (compendium p.39; spec p12-20): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)"
- **SEG-RULE-059** (compendium p.39; spec p12-20): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)"

### v2026-5 rule changes that touch this run

Segments sent by the run's requests: 100 (1,338), 102 (206), 105 (74), 111 (1,339), 130 (250). Appendix I tables sent in Segment 111: 003 (20), 004 (2), 005 (1,339), 006 (8), 007 (44), 009 (8), 013 (2), 014 (8), 018 (8), 028 (7), 029 (7), 030 (419), 031 (1,339), 032 (170), 034 (8), 040 (12), 041 (8), 042 (8), 049 (162), 055 (8), 060 (8), 082 (10).

7 rule(s) of these segments / tables are new or updated in v2026-5 - the AI review checks each one against the test data ([ATL105_AI_Review_Worklist.md](ATL105_AI_Review_Worklist.md), part A):

- **CODE-RULE-063** (compendium p.293; spec pAF-1, pI-88) [new in v2026-5]: "Incremental Auth (App AF): Seg 111 Table 082 Incremental Auth Data (Terminal Transaction Number, unique per terminal for each open IA) should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063). (new v2026-5) pAF-1, pI-88" - about segment 111
- **VARINFO-RULE-188** (compendium p.262; spec pI-81) [new in v2026-5]: "Table 078 → total ≤999; every product code in 078 also present in Product Code Data Segment 102; applicable taxes already included in Standard Segment Transaction Amount (new v2026-5) pI-81" - about segment 102
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [new in v2026-5]: "Table 032 sub-table 11 → Reserved; not interpreted as Online Refund/Refund Authorization Indicator (new v2026-5) pI-27" - about info table I-032
- **VARINFO-RULE-195** (compendium p.263; spec pI-87–pI-88) [new in v2026-5]: "Discover Original/Estimated Auth and all subsequent txns (Incremental Auths, partial/full reversals, IA completions) → Table 082 Terminal Transaction Number (length 004) mandatory (new v2026-5) pI-87–pI-88" - about info table I-082
- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [new in v2026-5]: "Table 082 → TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes (new v2026-5) pI-88" - about info table I-082
- **ADDINFO-RULE-058** (compendium p.265; spec pK-30–pK-31) [new in v2026-5]: "Table 039 returned only when request had I-049/26; Table Length 001; value ∈ {1,2,3} (new v2026-5) pK-30–pK-31" - about info table I-049
- **ADDINFO-RULE-061** (compendium p.265; spec pK-33) [new in v2026-5]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y (new v2026-5) pK-33" - about info table I-049

Also new or updated, but about other card brands or networks only (not checked for a Discover Network Credit run): ELEM-B-RULE-140, VARINFO-RULE-197, ADDINFO-RULE-046, ADDINFO-RULE-051, ADDINFO-RULE-060, ADDINFO-RULE-062, ADDINFO-RULE-063.

Retired in v2026-5 and never used as a basis: VARINFO-RULE-063, VARINFO-RULE-160 (Online Refund - Table 032 sub-table 11 and Appendix X are Reserved).

## AI review (Copilot) - recorded in the ATL105 knowledge base

<!-- ATL105-KB:AI-REVIEW:BEGIN -->
Run key `discover_network_credit:main:20261130-165656-71b39c` - 27 result(s) recorded by the AI / SME review between 2026-11-30T18:10 and 2026-11-30T18:24: NEEDS_SME 10 · REJECTED 10 · COMPLIANT 4 · CONFIRMED 3. Every rule id and quote was checked against the ATL105 v2026-5 compendium when it was recorded (`add-finding` refuses anything else); corrected results are replaced by their correction.

| # | Result id | Verdict | Test case | Defect id | Field | Observed | Expected | Compendium basis | Confidence | Rationale | By |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `7866b4d3` | **COMPLIANT** | TC-010759 | NONE | Segment 111 -> Table 082 | `Table 082 (absent)` | Table 082 on Incremental Authorization transaction types | CODE-RULE-063 | high | Worklist main A1: Opened TD-TC-010759.json and its sidecar. The test case is a Purchase/Capture approved (BR5_TS1_TC3), not an Incremental Authorization series, so the rule's Table 082 expectation does not apply to this request. | copilot |
| 2 | `81d38d97` | **COMPLIANT** | TC-011486 | NONE | Segment 111 -> Table 078 | `(absent); ProductCode=400` | Table 078 constraints apply when Table 078 is sent | VARINFO-RULE-188 | high | Worklist main A2: Opened TD-TC-011486.json and its sidecar; tables sent: 005, 031, 030, not 078. The rule constrains Table 078 when it is sent and does not require inventing it for this request. | copilot |
| 3 | `96bdb078` | **COMPLIANT** | TC-010777 | NONE | Segment 111 -> Table 032 | `08001I` | Do not send or interpret sub-table 11 as a refund authorization indicator | VARINFO-RULE-167 | high | Worklist main A3: Opened TD-TC-010777.json and its sidecar; Table 032 carries sub-table(s) 08, not the reserved sub-table 11. | copilot |
| 4 | `7f9f29b6` | **COMPLIANT** | TC-010779 | NONE | Segment 111 -> Table 082 | `Present, length 004, value 6773` | Table 082 with a 4-character Terminal Transaction Number (mandatory for Discover) | VARINFO-RULE-195 | high | Worklist main A4: Opened TD-TC-010779.json and its sidecar. The 'Decision table: Purchase/Capture with incremental = original' (BR5_TS1_TC23) request sends Table 082 with length 004 (6773, an awaited client value). The Discover mandate is met. | copilot |
| 5 | `fe0ef1d7` | **NEEDS_SME** | TC-010779 | NONE | Segment 111 -> Table 082 | `6773; awaiting_client_value` | Unique TTN per open original IA; retained across its series | VARINFO-RULE-196 | medium | Worklist main A5: Opened TD-TC-010779.json and its sidecar, which explicitly awaits a unique client/simulator transaction ID for Table 082. A single original request with a provisional value cannot establish terminal-wide uniqueness or retention across subsequent transactions of the series. | copilot |
| 6 | `9f6b9295` | **NEEDS_SME** | TC-011002 | NONE | Request I-049/26; response K-039 | `I-049=021C; gating sub-table 26 absent; no captured response` | Check a returned Table 039 against its request gate | ADDINFO-RULE-058 | medium | Worklist main A6: Opened TD-TC-011002.json and its sidecar. The request lacks Table 049 sub-table 26, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 7 | `ef314044` | **NEEDS_SME** | TC-011002 | NONE | Request I-049/27; response K-045 | `I-049=021C; gating sub-table 27 absent; no captured response` | Check a returned Table 045 against its request gate | ADDINFO-RULE-061 | medium | Worklist main A7: Opened TD-TC-011002.json and its sidecar. The request lacks Table 049 sub-table 27, but no actual Segment 112 response is supplied; the response table's presence, value and length cannot be certified from a request. | copilot |
| 8 | `65f9fb9b` | **REJECTED** | TC-010773 | D-09 (FIELD_2) | Segment 100 -> AccountNumber | `6011821968912124 (BIN 601182, 16 digits, check digit valid)` | A 16-digit Discover Network Credit account number with a valid check digit; the MasterCard range does not apply | ELEM-A-RULE-003 | high | Worklist main C1: Opened TD-TC-010773.step1.purchase.json line 14. The validator applies the MasterCard range 51-55 / 2221-2720 to every card, but this is a test of Discover Network Credit; the ATL105 Account Number format is variable up to 24 bytes and the value passes the check-digit test, so the  | copilot |
| 9 | `e13834cb` | **NEEDS_SME** | TC-011596 | D-13 (FIELD_12) | Step 1 Segment 100 -> CardDiscretionaryBlockData | `0927; first Segment 111 table indicator 'AAA' (deliberately broken)` | Resolve the card-data layout against the actual source card data | ELEM-A-RULE-010 | medium | Worklist main C2: Opened TD-TC-011596.json (line 15) and the sidecar. The negative objective is 'Variable Information Indicator value not in its documented valid values', so the entry-mode table's indicator is the deliberate violation and the entry mode cannot be read from it. The basis rules descri | copilot |
| 10 | `63395d7c` | **CONFIRMED** | TC-011127 | D-01 (TOTALS_FLOW_MISMATCH) | Step 3 Segment 105 -> totals | `DS count 00001, amount 00000000, grand total 00000000` | count 00001, amount 00001500, grand total 00001500 for this flow | CODE-RULE-052 | high | Worklist main C3: Opened all 3 requests and sidecars and recomputed the Section 9.2 effect of the financial legs (step1 type 3 authorization only (AO bucket, outside the grand total) 1500; step2 type 0 purchase 1500): the expected card bucket is count 00001, amount 00001500, grand total 00001500, bu | copilot |
| 11 | `6d6f4843` | **REJECTED** | TC-011601 | C-03 (READY_WITH_PLACEHOLDER) | Test case status vs Segment 100 -> TerminalIdentifier | `status ready; TerminalIdentifier AAAAAAAAAAAAAAAAAAAAAAA` | No change: the terminal is an environment value or the deliberate violation of the test | - | high | Worklist main C4: Opened the definition, TD-TC-011601.json and the sidecar. The negative objective is 'Terminal Identifier one byte over its documented maximum length (22)': the Terminal Identifier 'AAAAAAAAAAAAAAAAAAAAAAA' is the intentionally malformed value under test, not a generated valid termi | copilot |
| 12 | `46528b6a` | **REJECTED** | TC-010759 | D-11 (FIELD_2) | Segment 100 -> AccountNumber | `6011732442251890 (BIN 601173, 16 digits, check digit valid)` | A 16-digit Discover Network Credit account number with a valid check digit; the MasterCard range does not apply | ELEM-A-RULE-003 | high | Worklist main C5: Opened TD-TC-010759.json line 14. The validator applies the MasterCard range 51-55 / 2221-2720 to every card, but this is a test of Discover Network Credit; the ATL105 Account Number format is variable up to 24 bytes and the value passes the check-digit test, so the MasterCard-rang | copilot |
| 13 | `4c6bc018` | **REJECTED** | TC-013941 | C-07 (X_NEG_RANDOM_TERMINAL) | Segment 100 -> TerminalIdentifier | `Segment 100 omitted; no TerminalIdentifier` | Do not infer a different generated terminal from an omitted segment | - | high | Worklist main C6: Opened TD-TC-013941.json. The negative objective (required segment 100 Standard Message Data Segment omitted) omits Segment 100; the finding's empty value comes from that design, not from an unregistered terminal. The recorded C-07 filter also treats the generated terminal as an en | copilot |
| 14 | `55075fdb` | **NEEDS_SME** | TC-011280 | S-05 (X_MOTO_COMPLETION_CODE) | Step 2 Segment 100 -> PromptCode | `6020` | BUYPASS-confirmed Mail/Phone completion Transaction Type | - | medium | Worklist main C7: Opened both Mail/Phone requests and sidecars. The completion step sends Transaction Type 6; the worklist names the completion-code choice as unresolved and no compendium rule read here decides it, so no other code is substituted. Files opened: TD-TC-011280.step1.moto-auth-only.json | copilot |
| 15 | `495d69cd` | **NEEDS_SME** | TC-010780 | C-04 (EXPECTED_RESPONSE_OPEN) | Expected Response Code | `any of 0, 2` | An operation-specific Response Code oracle | - | medium | Worklist main C8: Opened the test case definition, its request(s) and sidecar(s); the definition accepts several Response Codes (any of 0, 2) instead of one. Keep the unresolved oracle for the SME rather than assert a code not supplied by verified evidence. Files opened: TD-TC-010780.step1.purchase. | copilot |
| 16 | `98b4a814` | **NEEDS_SME** | TC-011127 | S-05 (EMV_COMPLETION_NO_CHIP_DATA) | Step 2 -> Segment 130 | `(absent)` | BUYPASS-confirmed chip-data requirements for this EMV completion | - | medium | Worklist main C9: Opened the original EMV request, the completion and their sidecars. The completion carries no chip-data segment; the worklist supplies no compendium basis that decides this completion-specific requirement. Files opened: TD-TC-011127.step1.auth-only.json, TD-TC-011127.step2.completi | copilot |
| 17 | `2240c8a7` | **NEEDS_SME** | TC-011002 | S-01 (COF_EXPIRY_FORMAT) | Segment 100 -> CardDiscretionaryBlockData | `0527` | Clarify the expiry format for stored credentials | ELEM-A-RULE-036 | medium | Worklist main C10: Opened TD-TC-011002.json. The opened request uses stored-credential entry mode 10, not manual entry. The cited MMYY rule is conditional on manually keyed cards and cannot decide the stored-credential layout. | copilot |
| 18 | `e03fc5a8` | **REJECTED** | TC-011020 | C-08 (X_SAME_REQUEST) | Segment 111 -> Table 004 (TC-011020 vs TC-011019) | `identical stand-in 782; expected 0 vs 0` | No test-data change: the client supplies the matching / differing codes | - | medium | Worklist main C11: Opened both definitions ('with cvv2 = true → approved' and 'with cvv2 = mismatch → approved (to confirm)'), both requests and sidecars. The requests share the same awaited stand-in for Table 004, and the sidecars declare that the client supplies the card's real code and, for the m | copilot |
| 19 | `debcc19f` | **NEEDS_SME** | TC-011127 | S-02 (TOTALS_AO_BUCKET) | Segment 105 -> AO bucket | `DS  ` | Clarify the AO bucket treatment after the flow | CODE-RULE-053 | medium | Worklist main C12: Opened the flow and its sidecars. The grand-total exclusion of AO is stated, but the rules read do not settle a separate AO bucket after this flow; the arithmetic finding of the same flow is reviewed separately and is not extended to this point. Files opened: TD-TC-011127.step1.au | copilot |
| 20 | `59fadbad` | **NEEDS_SME** | TC-011327 | S-06 (TOTALS_NEGATIVE_NET) | Segment 105 -> totals | `count 00001, amount 00000000, grand total 00000000` | BUYPASS-confirmed encoding of a negative amount after the return | CODE-RULE-052 | medium | Worklist main C13: Opened both requests and sidecars. The return reduces the dollar total, but no signed representation of a negative amount is established and the sidecar awaits the device totals. Files opened: TD-TC-011327.step1.return.json, TD-TC-011327.step2.totals.json. | copilot |
| 21 | `f9e51731` | **CONFIRMED** | TC-010798 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> AccountNumber | `6011662411517890` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E1: Opened TD-TC-010798.json (line 14) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected. | copilot |
| 22 | `834faae7` | **REJECTED** | TC-010798 | D-09 (FIELD_2) | Segment 100 -> AccountNumber | `6011662411517890 (BIN 601166, 16 digits, check digit valid)` | A 16-digit Discover Network Credit account number with a valid check digit; the MasterCard range does not apply | ELEM-A-RULE-003 | high | Worklist main E2: Opened TD-TC-010798.json line 14 and its sidecar (Account Number declared as an awaited client value). The validator applies the MasterCard range 51-55 / 2221-2720 to every card, but this is a test of Discover Network Credit; the ATL105 Account Number format is variable up to 24 by | copilot |
| 23 | `8b4cba14` | **CONFIRMED** | TC-010792 | I-12 (KB_DECLARED_STAND_IN) | Standard Message Data Segment -> EncryptedPINBlockData | `7B8798D87DCBE546BD6AE8B759EB6D83A095` | Replace with the client value declared by the matching sidecar | - | high | Worklist main E3: Opened TD-TC-010792.json (line 16) and its test_data_meta sidecar; valueSubstitutions declares this exact wireKey and sentValue as awaiting_client_value. The comparison-only finding is awaiting input, not a test-data defect; unrelated format/content findings are not rejected. | copilot |
| 24 | `ba9bb55f` | **REJECTED** | TC-011291 | D-11 (FIELD_2) | Segment 100 -> AccountNumber | `6011603841878445 (BIN 601160, 16 digits, check digit valid)` | A 16-digit Discover Network Credit account number with a valid check digit; the MasterCard range does not apply | ELEM-A-RULE-003 | high | Worklist main E4: Opened TD-TC-011291.json line 14 and its sidecar (Account Number declared as an awaited client value). The validator applies the MasterCard range 51-55 / 2221-2720 to every card, but this is a test of Discover Network Credit; the ATL105 Account Number format is variable up to 24 by | copilot |
| 25 | `2d69f27c` | **REJECTED** | TC-011015 | D-09 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a Discover Network Credit card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P2 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-011015.step1.purchase.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the  | copilot |
| 26 | `5d7a8c04` | **REJECTED** | TC-011002 | D-11 (COF_INDICATORS_MISSING) | Step 1 Segment 111 -> Table 056 sub-table 09 | `Table 005=101, 032=08001C, 049=021C; Table 056 not sent` | No Table 056 sub-table 09 for a Discover Network Credit card; the COF indicators 032/08 and 049/02 are sent | - | high | Additional review of easy-read card P8 (COF_INDICATORS_MISSING, not in the worklist): opened TD-TC-011002.json and its sidecar. The subsequent credential-on-file request already sends Table 032/08=C and Table 049/02=C. The only item the validator misses is Table 056 sub-table 09, the MasterCard MIT/ | copilot |
| 27 | `9f07d88d` | **REJECTED** | TC-010791 | D-11 (FIELD_105_13) | Step 2 Segment 105 -> CardLabel | `'DS'` | 'DS' (Section 9.2 category of this flow), as sent | - | high | Additional review of easy-read card P9 (FIELD_105_13, not in the worklist): opened TD-TC-010791.step1.purchase.json, TD-TC-010791.step2.totals.json. The totals request (line 20) uses the 'DS' category and Discover Network transactions, which Section 9.2 groups under 'DS'. The validator expects the C | copilot |

Quoted compendium text (word for word, with the source it was verified in):

- **CODE-RULE-063** (compendium p.293; spec pAF-1, pI-88) [result 1]: "should be on all IA transaction types; mandatory for Discover; optional but strongly recommended for Visa/MC/Amex (with Table 063)"
- **VARINFO-RULE-188** (compendium p.262; spec pI-81) [result 2]: "every product code in 078 also present in Product Code Data Segment 102"
- **VARINFO-RULE-167** (compendium p.262; spec pI-27) [result 3]: "Table 032 sub-table 11 → Reserved"
- **VARINFO-RULE-195** (compendium p.263; spec pI-87–pI-88) [result 4]: "Table 082 Terminal Transaction Number (length 004) mandatory"
- **VARINFO-RULE-196** (compendium p.263; spec pI-88) [result 5]: "TTN unique per Original (Estimated) Auth; identical value on all subsequent txns tied to that original until the IA series completes"
- **ADDINFO-RULE-058** (compendium p.265; spec pK-30–pK-31) [result 6]: "Table 039 returned only when request had I-049/26"
- **ADDINFO-RULE-061** (compendium p.265; spec pK-33) [result 7]: "Table 045 Applied Special Service (length 001, numeric) returned only if I-049/27 = Y"
- **ELEM-A-RULE-003** (compendium p.79; spec p13-23/24) [result 8]: "variable, ≤24 bytes"
- **ELEM-A-RULE-010** (compendium p.79; spec p13-24, p13-31) [result 9]: "Track 2 swipe → data between sentinels split at ="
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 10]: "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount"
- **ELEM-A-RULE-003** (compendium p.79; spec p13-23/24) [result 12]: "variable, ≤24 bytes"
- **ELEM-A-RULE-036** (compendium p.80; spec p13-32) [result 17]: "Manually keyed card → expiration date MMYY in No. 12"
- **CODE-RULE-053** (compendium p.292; spec p9-8) [result 19]: "Grand total excludes AO, SV1, SV3, SV4, HD"
- **CODE-RULE-052** (compendium p.292; spec p9-8) [result 20]: "Merchandise Return +count/−amount"
- **ELEM-A-RULE-003** (compendium p.79; spec p13-23/24) [result 22]: "variable, ≤24 bytes"
- **ELEM-A-RULE-003** (compendium p.79; spec p13-23/24) [result 24]: "variable, ≤24 bytes"
- **ATL105 2026-3, PDF p.142** [result 25]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type"
- **ATL105 2026-3, PDF p.142** [result 26]: "used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type"
- **ATL105 2026-3, PDF p.69** [result 27]: "DS Discover® Network, Diners Club®, JCB®"
<!-- ATL105-KB:AI-REVIEW:END -->

<a id="appendix"></a>

## Appendix - run files checked, documents and how this sheet was produced

The run's `MANIFEST.json` lists 2,898 files with their SHA-256; 2,898 of them are in the folder. Files these test cases use:

| File | SHA-256 | Same as MANIFEST.json |
|---|---|---|
| [test_cases/test_cases.jsonl](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_cases/test_cases.jsonl) | `54403f4ad9ac4b65…` | yes |
| [test_data/TD-TC-010773.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010773.step1.purchase.json) | `9d3f11d75a9c4fdc…` | yes |
| [test_data/TD-TC-010773.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010773.step2.reversal.json) | `2338517615fdcc0f…` | yes |
| [test_data/TD-TC-011015.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011015.step1.purchase.json) | `0257585245e246ee…` | yes |
| [test_data/TD-TC-011015.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011015.step2.reversal.json) | `4f3a1bcd9f1c8dd3…` | yes |
| [test_data/TD-TC-011596.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011596.json) | `f7fdee616fb19ea3…` | yes |
| [test_data/TD-TC-011597.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011597.json) | `e9d7a9ce8fe800b0…` | yes |
| [test_data/TD-TC-011127.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step1.auth-only.json) | `afa8df0d1d4f231d…` | yes |
| [test_data/TD-TC-011127.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step2.completion.json) | `08ab7a9cf1ef32e7…` | yes |
| [test_data/TD-TC-011127.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011127.step3.totals.json) | `6bb7dc12cdc8bf0a…` | yes |
| [test_data/TD-TC-011150.step1.auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step1.auth-only.json) | `0420f215319488f5…` | yes |
| [test_data/TD-TC-011150.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step2.completion.json) | `4ba100056cd3afa7…` | yes |
| [test_data/TD-TC-011150.step3.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011150.step3.totals.json) | `8e422d90e030f52c…` | yes |
| [test_data/TD-TC-010759.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010759.json) | `9047341ed5029ef3…` | yes |
| [test_data/TD-TC-010791.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010791.step1.purchase.json) | `e2940cda83cff3c0…` | yes |
| [test_data/TD-TC-010791.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010791.step2.totals.json) | `099d0000d8896087…` | yes |
| [test_data/TD-TC-011002.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011002.json) | `a4450ff53fb78328…` | yes |
| [test_data/TD-TC-013941.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-013941.json) | `224d0177745e1b9a…` | yes |
| [test_data/TD-TC-011280.step1.moto-auth-only.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011280.step1.moto-auth-only.json) | `35240ebde2014e8b…` | yes |
| [test_data/TD-TC-011280.step2.completion.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011280.step2.completion.json) | `be9d250ab04a7b55…` | yes |
| [test_data/TD-TC-010780.step1.purchase.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010780.step1.purchase.json) | `71fb6cbc890f8c79…` | yes |
| [test_data/TD-TC-010780.step2.reversal.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010780.step2.reversal.json) | `0e4d5a89709f80fb…` | yes |
| [test_data/TD-TC-010792.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010792.json) | `3a1c37a523c984e4…` | yes |
| [test_data/TD-TC-010799.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-010799.json) | `c4e84cc7e6e8fd33…` | yes |
| [test_data/TD-TC-011020.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011020.json) | `49f08bd8abb43720…` | yes |
| [test_data/TD-TC-011327.step1.return.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011327.step1.return.json) | `fc78d06fef070f20…` | yes |
| [test_data/TD-TC-011327.step2.totals.json](../../../../../../../Downloads/65_BR_dump_27_11/discover_network_credit/test_data/TD-TC-011327.step2.totals.json) | `e1eb1c173560daba…` | yes |

The other 1,387 test data files of the run were read as well, for the checks across test cases (Sequence Number per terminal, identical requests).

| Document | What it is |
|---|---|
| [Result_MD_Folder/ATL105-TD-Validation-Summary.md](Result_MD_Folder/ATL105-TD-Validation-Summary.md) | Summary: every finding with the ATL105 section, PDF page, printed page and exact text, how to check it by hand and the fix |
| [Result_MD_Folder/TC-010773.md](Result_MD_Folder/TC-010773.md) | BR5_TS1_TC17: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-011015.md](Result_MD_Folder/TC-011015.md) | BR5_TS7_TC10: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-011596.md](Result_MD_Folder/TC-011596.md) | BR5_TS12_TC2: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-011597.md](Result_MD_Folder/TC-011597.md) | BR5_TS29_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-011127.md](Result_MD_Folder/TC-011127.md) | BR5_TS11_TC20: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-011150.md](Result_MD_Folder/TC-011150.md) | BR5_TS12_TC21: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-010759.md](Result_MD_Folder/TC-010759.md) | BR5_TS1_TC3: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-010791.md](Result_MD_Folder/TC-010791.md) | BR5_TS1_TC35: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-011002.md](Result_MD_Folder/TC-011002.md) | BR5_TS7_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-013941.md](Result_MD_Folder/TC-013941.md) | BR5_TS21_TC1: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-011280.md](Result_MD_Folder/TC-011280.md) | BR5_TS19_TC4: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-010780.md](Result_MD_Folder/TC-010780.md) | BR5_TS1_TC24: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-010792.md](Result_MD_Folder/TC-010792.md) | BR5_TS1_TC36: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-010799.md](Result_MD_Folder/TC-010799.md) | BR5_TS1_TC43: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-011020.md](Result_MD_Folder/TC-011020.md) | BR5_TS7_TC15: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Result_MD_Folder/TC-011327.md](Result_MD_Folder/TC-011327.md) | BR5_TS21_TC8: every segment and field of the test data against ATL105, how the data was generated, what is missing, the ATL105 text |
| [Manual Validation/TC-010773-Manual-Validation.md](Manual%20Validation/TC-010773-Manual-Validation.md) | BR5_TS1_TC17: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-011015-Manual-Validation.md](Manual%20Validation/TC-011015-Manual-Validation.md) | BR5_TS7_TC10: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-011596-Manual-Validation.md](Manual%20Validation/TC-011596-Manual-Validation.md) | BR5_TS12_TC2: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-011597-Manual-Validation.md](Manual%20Validation/TC-011597-Manual-Validation.md) | BR5_TS29_TC1: step-by-step manual validation guide with the ATL105 extracts |
| [Manual Validation/TC-010759-Manual-Validation.md](Manual%20Validation/TC-010759-Manual-Validation.md) | BR5_TS1_TC3: step-by-step manual validation guide with the ATL105 extracts |

Produced with (from `core-auth-ai-validation-framework/regression-artifact-validator`): `python knowledge_base/atl105_kb.py validate-run --run C:\Users\F5QGZOJ\Downloads\65_BR_dump_27_11\discover_network_credit --out "C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\65_BR_dump_27_11_output\discover_network_credit" --label 65BR-27-11 --compare-to mastercard_Credit_27_11_24:main:20261127-171107-62a3bc`. The validator ran on all 820 test cases of the run; this sheet covers the test cases above.

